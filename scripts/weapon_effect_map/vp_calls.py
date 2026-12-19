r"""VFX preview: which EPV call IDs each animation clip fires and when (lmt clip +0x58 -> TIML data, timeline nTimelineParam::EffectParameter1,
KeyFrameNN = frame, WorkNoNN = call ID). usage: python vp_calls.py <lmt> [clip ...] -> JSON lines {clip, frames, calls[(frame, id)]}"""
import sys, struct, json
import os; sys.path.insert(0, os.environ.get("MHW_EFX_EDITOR", "."))   # folder of the EFX Editor add-on
from efx_format.timl import _parse_data, decode_keyframe
import efx_format.timl.names as N
NM = {}
for _v in vars(N).values():
    if isinstance(_v, dict): NM.update({k: v for k, v in _v.items() if isinstance(k, int) and isinstance(v, str)})
def calls(d, clip_off):
    tl = struct.unpack_from("<Q", d, clip_off + 0x58)[0]; frames = struct.unpack_from("<I", d, clip_off + 12)[0]
    if not tl: return frames, []
    td = _parse_data(d, tl, 0, len(d)); out = []
    for ty in td.types:
        if ty.timeline_param_hash != 0x6B32DCF6: continue
        tr = {NM.get(t.datatype_hash, hex(t.datatype_hash)): t for t in ty.transforms}
        for name, t in tr.items():
            if not name.startswith("WorkNo"): continue
            ids = [decode_keyframe(k.raw, t.data_type, t.datatype_hash)["subs"][0]["value"] for k in t.keyframes]
            cid = next((v for v in ids if v not in (0, -1)), None); kf = tr.get("KeyFrame" + name[6:])
            if cid is None or kf is None: continue
            for k in kf.keyframes:   # KeyFrameNN switches to 1 = the call fires at that frame
                if decode_keyframe(k.raw, kf.data_type, kf.datatype_hash)["subs"][0]["value"] == 1: out.append((round(k.frame_timing, 1), int(cid), name))
    return frames, sorted(out)
if __name__ == "__main__":
    d = open(sys.argv[1], "rb").read(); n = struct.unpack_from("<H", d, 6)[0]; offs = [struct.unpack_from("<Q", d, 0x10 + 8 * i)[0] for i in range(n)]
    want = [int(x) for x in sys.argv[2:]] or range(n)
    for i in want:
        if not offs[i]: continue
        fr, cl = calls(d, offs[i])
        if cl: print(json.dumps(dict(clip=i, frames=fr, calls=cl)))
