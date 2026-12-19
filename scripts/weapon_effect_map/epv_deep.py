r"""EPV3 call-table reader : pure Python via the EFX add-on's epv_format (no Blender).
  python epv_deep.py dump <epv3>            -> one line per record: group, record, efx path(s), bone, position, epv colour slots in use
  python epv_deep.py diff <epv3 A> <epv3 B> -> records that differ (by group/record index)"""
import sys, os
sys.path.insert(0, os.environ.get("MHW_EFX_EDITOR", "."))   # folder of the EFX Editor add-on; sys.stdout.reconfigure(encoding="utf-8")
from epv_format.epv import EPVFile
def load(p):
    d = open(p, "rb").read(); e = EPVFile.parse(d); assert e.serialize() == d, "roundtrip"
    return e
def rec_line(g, i, r):
    paths = [p for p in r.packed_path if p]; cols = [(c.efxslot, c.hexcolor, round(c.saturation, 2)) for c in r.epvColor if c.efxslot or c.saturation]
    return "G%03d R%02d id%-3d bone %-4d pos %s rot %s %s%s" % (g.groupID, i, r.recordID, r.boneID, tuple(round(x, 1) for x in r.position), tuple(round(x, 1) for x in r.rotation),
           paths, ("  colours " + str(cols)) if cols else "")
def dump(p):
    e = load(p); print("EPV %s groups %d records %d trails %d epvPath '%s'" % (os.path.basename(p), len(e.groups), sum(len(g.records) for g in e.groups), len(e.trails), e.epvPath))
    for g in e.groups:
        for i, r in enumerate(g.records): print(" ", rec_line(g, i, r))
    for t in e.trails: print("  TRAIL id %d -> block %d record %d" % (t.trailID, t.blockID, t.recordID))
def diff(a, b):
    A, B = load(a), load(b); GA = {g.groupID: g for g in A.groups}; GB = {g.groupID: g for g in B.groups}
    print("DIFF %s -> %s" % (os.path.basename(a), os.path.basename(b)))
    for gid in sorted(set(GA) | set(GB)):
        ga, gb = GA.get(gid), GB.get(gid)
        if not ga: print("  + group", gid, [rec_line(gb, i, r) for i, r in enumerate(gb.records)]); continue
        if not gb: print("  - group", gid); continue
        for i in range(max(len(ga.records), len(gb.records))):
            ra = ga.records[i] if i < len(ga.records) else None; rb = gb.records[i] if i < len(gb.records) else None
            if ra != rb: print("  ~ A", rec_line(ga, i, ra) if ra else None); print("    B", rec_line(gb, i, rb) if rb else None)
    if A.trails != B.trails: print("  trails differ", A.trails, B.trails)
if __name__ == "__main__":
    {"dump": lambda: dump(sys.argv[2]), "diff": lambda: diff(sys.argv[2], sys.argv[3])}[sys.argv[1]]()
