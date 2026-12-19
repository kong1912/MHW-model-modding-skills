r"""EFX deep reader : parses an .efx with the EFX Editor add-on's own pure-Python model
(efx_format, no Blender) and returns every entry with every decoded field.
  python efx_deep.py dump <efx> [out.json]        -> text summary (+ full JSON)
  python efx_deep.py diff <efx A> <efx B>         -> entry-by-entry, field-by-field differences (by entry label)
Library use: load(path) -> dict {header, labels, play_list (EOF), actions, externs, entries[{label, body, blocks[{name, fields}]}], subselect}"""
import sys, os, json, struct
sys.path.insert(0, os.environ.get("MHW_EFX_EDITOR", "."))   # folder of the EFX Editor add-on
sys.stdout.reconfigure(encoding="utf-8")
from efx_format.efxfile import EFXFile, EntryData, RootBody
from efx_format.hashes import HASH_TO_NAME, PLAYEFX, PLAYEMITTER

def _clean(v):
    if isinstance(v, float): return round(v, 4)
    if isinstance(v, (list, tuple)): return [_clean(x) for x in v]
    if isinstance(v, dict): return {k: _clean(x) for k, x in v.items()}
    if isinstance(v, bytes): return v.decode("utf-8", "replace").rstrip("\x00") if len(v) < 300 and all(32 <= c < 127 or c == 0 for c in v) else "<%d bytes>" % len(v)
    return v

def load(path):
    data = open(path, "rb").read(); f = EFXFile.parse(data); h = f.header
    out = {"path": path, "size": len(data), "roundtrip": f.serialize() == data, "main_opaque": f.main_opaque,
           "header": {"version": h.version, "is_3d": h.is_3d, "bodies": h.count_body, "play": h.count_play, "extern": h.count_extern,
                      "subselect": h.count_subselect, "eof": h.count_eof, "double_buffer": h.double_buffer},
           "labels": f.labels, "play_list": list(f.eof_ints), "actions": [], "externs": [], "entries": [], "subselect": []}
    for a in f.play:
        acts = []
        for e in a.entries:
            if e.type_hash == PLAYEFX:
                pl = struct.unpack_from("<i", e.raw, 4)[0]; acts.append({"type": "PLAYEFX", "path": e.raw[64:64 + pl].decode("utf-8", "replace").rstrip("\x00"), "raw_head": list(struct.unpack_from("<16i", e.raw, 0))})
            else:
                n = struct.unpack_from("<i", e.raw, 52)[0]; acts.append({"type": "PLAYEMITTER", "targets": list(struct.unpack_from("<%di" % n, e.raw, 56)), "head": list(struct.unpack_from("<13i", e.raw, 0))})
        out["actions"].append({"play_type": a.play_type, "entries": acts})
    for x in f.extern:
        items = []
        for it in x.items:
            items.append({"type": HASH_TO_NAME.get(it.type_hash, "0x%08X" % it.type_hash), "unkn": it.unkn, "n": it.attr_count, "bytes": len(it.data_bytes)})
        out["externs"].append({"attr_type": HASH_TO_NAME.get(x.attr_type, "0x%08X" % x.attr_type), "items": items})
    labels = list(f.labels); na = len(f.play)   # label table = Actions first, then every main body
    for i, body in enumerate(f.main):
        if isinstance(body, RootBody) or not isinstance(body, EntryData):
            out["entries"].append({"index": i, "label": "<root>", "body": "ROOT", "blocks": []}); continue
        ent = {"index": i, "label": labels[i + na] if i + na < len(labels) else "#%d" % i, "body": HASH_TO_NAME.get(body.body_type, "0x%08X" % body.body_type),
               "timl_bytes": body.timl_length, "blocks": []}
        for b in body.attr_blocks:
            try: vals = b.decode()
            except Exception as ex: vals = {"_decode_error": str(ex)}
            ent["blocks"].append({"name": b.name, "fields": _clean(vals) if vals is not None else {"_opaque_bytes": len(b.data_bytes)}})
        out["entries"].append(ent)
    for t in f.subselect: out["subselect"].append({"type": t.table_type, "entries": list(t.entries)})
    return out

KEYF = ("path", "Path", "jointNo", "boneNo", "spawnNum", "intervalFrame", "loopNum", "spawnFrame", "appearFrame", "keepFrame", "vanishFrame",
        "blendStateType", "blendMode", "color", "Color", "width", "length", "scale", "brightness", "emissive", "speed", "translate", "rotate",
        "sequenceNo", "playSpeed", "particleUseLocal", "maxParticles", "shapeType", "size", "gravity", "indefinite")
def summary(d):
    print("FILE %s  %d bytes  roundtrip=%s  entries=%d  play_list(EOF)=%s  actions=%d  externs=%d" % (os.path.basename(d["path"]), d["size"], d["roundtrip"],
          len(d["entries"]) - 1, d["play_list"], len(d["actions"]), len(d["externs"])))
    for a_i, a in enumerate(d["actions"]): print("  ACTION %d type %d -> %s" % (a_i, a["play_type"], [(e["type"], e.get("path") or e.get("targets")) for e in a["entries"]]))
    for e in d["entries"]:
        if e["body"] == "ROOT": continue
        on = (e["index"]) in d["play_list"] or (e["index"] - 1) in d["play_list"]
        print("  [%2d] %-26s %-10s blocks: %s" % (e["index"], e["label"], e["body"], ",".join(b["name"] for b in e["blocks"])))
        for b in e["blocks"]:
            fs = b["fields"]; keep = {k: v for k, v in fs.items() if any(s in k for s in KEYF)} if isinstance(fs, dict) else {}
            if keep: print("        %-16s %s" % (b["name"], json.dumps(keep, ensure_ascii=False)[:600]))

def diff(a, b):
    A = {e["label"]: e for e in a["entries"]}; B = {e["label"]: e for e in b["entries"]}
    print("DIFF %s -> %s" % (os.path.basename(a["path"]), os.path.basename(b["path"])))
    print("  play_list %s -> %s" % (a["play_list"], b["play_list"]))
    for k in A:
        if k not in B: print("  - removed entry", k)
    for k in B:
        if k not in A: print("  + new entry", k, B[k]["body"], [x["name"] for x in B[k]["blocks"]]); continue
        ea, eb = A[k], B[k]; na = [x["name"] for x in ea["blocks"]]; nb = [x["name"] for x in eb["blocks"]]
        if na != nb: print("  ~ %s blocks %s -> %s" % (k, na, nb))
        for x, y in zip(ea["blocks"], eb["blocks"]):
            if x["name"] != y["name"] or x["fields"] == y["fields"]: continue
            fx, fy = x["fields"], y["fields"]
            ch = {f: (fx.get(f), fy.get(f)) for f in set(fx) | set(fy) if fx.get(f) != fy.get(f)} if isinstance(fx, dict) and isinstance(fy, dict) else "opaque"
            print("  ~ %-24s %-15s %s" % (k, x["name"], json.dumps(ch, ensure_ascii=False)[:900]))

if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "dump":
        d = load(sys.argv[2]); summary(d)
        if len(sys.argv) > 3: json.dump(d, open(sys.argv[3], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    elif cmd == "diff": diff(load(sys.argv[2]), load(sys.argv[3]))
