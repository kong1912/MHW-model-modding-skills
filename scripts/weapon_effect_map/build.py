"""Vanilla weapon effect facts, one text file per weapon class: call table (epv3) x animation calls (lmt TIML) x move names (fsm) x shells (shlp) x efx contents.
  python build.py <out dir> <UNPACKED_CHUNKS> <EFX Editor add-on folder> <Player-Weapon-Action-IDs.md> [00 03 ...]
The EFX Editor add-on folder is the one holding efx_format/ and epv_format/. The .md is the raw page from the Ezekial711 wiki. Needs MHW_SHLP_KEY (see shlp_read.py)."""
import sys,os,glob,struct,re,json,collections
H=os.path.dirname(os.path.abspath(__file__))
if len(sys.argv)<5: sys.exit(__doc__)
OUT,G,ED,WIKI=sys.argv[1:5]; G=os.path.abspath(G); sys.path[:0]=[H,ED]; ONLY=sys.argv[5:]; sys.argv=sys.argv[:1]
import vp_calls, efx_deep, epv_deep
from xfs_read import parse as xfs; from shlp_read import decode
sys.stdout.reconfigure(encoding="utf-8")
W=[("00","two","Great Sword","Greatsword"),("01","one","Sword and Shield",0),("02","sou","Dual Blades",0),("03","swo","Long Sword","Longsword"),("04","ham","Hammer",0),("05","hue","Hunting Horn",0),
   ("06","lan","Lance",0),("07","gun","Gunlance",0),("08","saxe","Switch Axe",0),("09","caxe","Charge Blade",0),("10","rod","Insect Glaive",0),("11","bow","Bow",0),("12","hbg","Heavy Bowgun",0),("13","lbg","Light Bowgun",0)]
def wiki():
    d=collections.defaultdict(dict); c=None
    for l in open(WIKI,encoding="utf-8"):
        if l.startswith("# "): c=l[2:].strip()
        m=re.match(r"\|?\s*(\d+)\s*\|\s*([^|]+)",l)
        if m and c: d[c][int(m[1])]=m[2].strip().split("::")[-1]
    return d
WK=wiki()
def short(p): return p.replace("\\","/").replace("vfx/efx/","") if p else p
def fsm(n):
    r=xfs(rf"{G}\hm\wp\wp{n}\wp{n}_action.fsm"); out={}
    def cl(c):
        for nd in c["mpNodeList"]:
            a=m=None
            for p in nd["mpProcessList"]:
                for q in p["mpParameter"]:
                    if not q: continue
                    if "ActionNo" in q: a=q["ActionNo"][0]["EnumValue"][0]
                    if "MotionNo" in q: m=(q["MotionNo"][0],q["MotionNo_Phase1"][0])
            out[nd["mId"][0]]=dict(name=nd["mName"][0],act=a,mot=m,to=[k["mDestinationNodeId"][0] for k in nd["mpLinkList"]])
            for s in nd["mpSubCluster"]:
                if s: cl(s)
    cl(r["mpRootCluster"][0]); return out
def calls(p):
    d=open(p,"rb").read(); n=struct.unpack_from("<H",d,6)[0]; ev=collections.defaultdict(list); fr={}
    for i in range(n):
        o=struct.unpack_from("<Q",d,0x10+8*i)[0]
        if not o: continue
        f,c=vp_calls.calls(d,o); fr[i]=f
        for t,cid,_ in c: ev[cid].append((i,t))
    return ev,fr
SL="Body Muzzle GroundHit WallHit ObjectHit DelaySet LifeEnd Locus EmReflect Custom0 Custom1 Custom2".split()
def shell(p):
    """field order from Synthlight/MHW-Editor wiki .shlp template"""
    x=decode(open(p,"rb").read()); o=12
    def s():
        nonlocal o
        h=struct.unpack_from("<I",x,o)[0]; o+=4
        if not h: return None
        e=x.index(b"\0",o); v=x[o:e].decode(); o=e+1; return v
    def u(k=1):
        nonlocal o
        v=struct.unpack_from("<%dI"%k,x,o); o+=4*k; return v
    mod=s(); efx=[s() for _ in SL]; [s() for _ in SL]; body=u(2); muz=u(2); joint=x[o:o+4].hex(); o+=4
    s(); u(); s(); u(5); n=u()[0]; assert n<64,(p,n); ch=[]
    for _ in range(n): ch.append(s()); u(3)
    scr,wall=u(2),u(2); u(2); obj=u(2); o+=14; u(5); u(5); loc=u(2)
    ix=dict(Body=body,Muzzle=muz,GroundHit=scr,WallHit=wall,ObjectHit=obj,Locus=loc)
    return dict(mod=mod,children=[os.path.basename(c.replace("\\","/")) for c in ch if c],slots=[(k,e,ix.get(k)) for k,e in zip(SL,efx) if e])
def tab(p): return epv_deep.load(p)
def rid(tb,gid,eid):
    for g in tb.groups:
        if g.groupID==gid:
            return [short(q) for r in g.records if r.recordID==eid for q in r.packed_path if q] or None
def cols(r): return " ".join("s%d=%s"%(c.efxslot,",".join(map(str,c.hexcolor[:3]))) for c in r.epvColor if c.efxslot)
def v(x): return x if not isinstance(x,list) else x
def efx(p):
    f=G+"\\vfx\\efx\\"+p.replace("/","\\")+".efx"
    if not os.path.exists(f): return "  (file not found in our unpacked chunks)\n"
    try: d=efx_deep.load(f)
    except Exception as e: return "  (unreadable: %r)\n"%e
    L=["  %d bytes, %d entries, plays %d directly%s"%(d["size"],sum(e["body"]!="ROOT" for e in d["entries"]),len(d["play_list"]),", main section opaque" if d["main_opaque"] else "")]
    for i,a in enumerate(d["actions"]): L.append("  action %d '%s' -> %s"%(i,d["labels"][i] if i<len(d["labels"]) else "?",[short(e.get("path")) if e.get("path") else [d["entries"][t]["label"] if t<len(d["entries"]) else t for t in e["targets"]] for e in a["entries"]]))
    for x in d["externs"]: L.append("  extern %s x%d"%(x["attr_type"],len(x["items"])))
    R={"BILLBOARD","BILLBOARD3D","PLANE","RIBBON","RIBBONBLADE","MESH","PLEMISSIVE","PARENTEMISSIVE","PTBEHAVIOR","DUMMY","POINTLIGHT"}
    for e in d["entries"]:
        if e["body"]=="ROOT": continue
        b={x["name"]:x["fields"] for x in e["blocks"]}; kinds=[k for k in b if k in R] or [k for k in b if k not in("TRANSFORM3D","PARENTOPTIONS","SPAWN","LIFE","SHADERSETTINGS","RANDOMFIX")][:3]
        g=lambda k,n,z=None:(b.get(k) or {}).get(n,z); s=[]
        s.append("%s [%d] %s <%s>"%("PLAY" if e["index"] in d["play_list"] else "act ",e["index"],e["label"],"+".join(kinds)))
        s.append("joint %s local %s"%(g("PARENTOPTIONS","jointNo"),g("PARENTOPTIONS","particleUseLocal")))
        s.append("n=%sx%s every %s delay %s"%(g("SPAWN","spawnNum"),g("SPAWN","loopNum"),g("SPAWN","intervalFrame"),g("SPAWN","emitterDelayFrame")))
        s.append("life %s/%s/%s%s"%(g("LIFE","appearFrame"),g("LIFE","keepFrame"),g("LIFE","vanishFrame")," FOREVER" if g("LIFE","indefiniteLifespan") else ""))
        for k in kinds:
            F=b[k] or {}; keep={n:F[n] for n in("scale","width","length","color","emissive","emissiveColor","emissiveStrength","emissiveColorRate","brightness","mod3Path","path1","path","behaviorName","name","correctColorNo","colorCorrectColorNo","epvcolor_0","epvColorSlot","widthDirection","interpolationCount","contractionSpeed") if n in F and F[n] not in(0,None,"")}
            for n in F:
                if ("orrectColorNo" in n or "epv" in n.lower()) and F[n] and n not in keep and isinstance(F[n],int): keep[n]=F[n]
            if keep: s.append(k+str(keep))
            if k=="PTBEHAVIOR" and not keep: s.append("PTBEHAVIOR "+json.dumps(F,ensure_ascii=False)[:260])
        if b.get("RGBFIRE"): s.append("fire %s smoke %s%s"%(g("RGBFIRE","fireColor")[:3],g("RGBFIRE","smokeColor")[:3],"".join(" %s=%s"%(n,g("RGBFIRE",n)) for n in("fireColorParam_correctColorNo","smokeColorParam_correctColorNo") if g("RGBFIRE",n))))
        if g("UVSEQUENCE","path"): s.append("uvs %s#%s"%(g("UVSEQUENCE","path").replace("\\","/").replace("vfx/uvs/",""),g("UVSEQUENCE","sequenceNo")))
        if b.get("MATERIAL"): s.append("tex "+" ".join(sorted({os.path.basename(str(z).replace("\\","/")) for n,z in b["MATERIAL"].items() if "ath" in n and isinstance(z,str) and "\\" in z}))[:240])
        if b.get("SHADERSETTINGS"): s.append("blend %s"%g("SHADERSETTINGS","blendStateType"))
        ex=[k for k in b if k in("REFRACTION","UVCONTROL","NOISE","ROTATEANIM","SCALEANIM","VELOCITY3D","EMITTERSHAPE3D","EXTERNREFERENCE","MASTERONLY","BLINK","LUMINANCEBLEED","PTCOLLISION","PTLIFE","FLOWMAP")]
        if ex: s.append("+"+",".join(ex))
        tr=g("TRANSFORM3D","resize")
        if tr and any(abs(q-1)>1e-3 for q in tr[::2]): s.append("resize %s"%tr[::2])
        L.append("  "+" | ".join(s))
    return "\n".join(L)+"\n"
def run(n,cls,name,wk):
    F=[]; P=F.append; ac=WK[wk or name]; fs=fsm(n); ev,fr=calls(rf"{G}\hm\wp\wp{n}\mot\w{n}_00\w{n}_00.lmt")
    main=G+(r"\wp\hbg\epv\hm_wbc.epv3" if cls in("hbg","lbg") else rf"\wp\{cls}\epv\hm_wp{n}.epv3"); tb=tab(main)
    P(f"# RAW FACTS {name} (wp{n}, folder wp/{cls})\nMain table: {os.path.relpath(main,G)}; clips used {len(fr)}, with calls {len({c for x in ev.values() for c,_ in x})}. Frames = clip frames as stored in the lmt.\n")
    P("## 1. MOVE GRAPH (wpNN_action.fsm): node id | Japanese dev name | action number = exe name | connector clip | goes to")
    for i,x in fs.items(): P(f"{i} | {x['name']} | {x['act'] if x['act'] is not None else '-'}{' = '+ac.get(x['act'],'(group/unknown)') if x['act'] is not None else ''} | {x['mot'] or ''} | -> {x['to']}")
    P("\n## 2. Connector clips (MEASURED: clip number -> between which moves)")
    cc=collections.defaultdict(set)
    for i,x in fs.items():
        if x["mot"]:
            src=[fs[j]["name"] for j in fs if i in fs[j]["to"]]; dst=[fs[j]["name"] for j in x["to"] if j in fs]
            for m in x["mot"]:
                if m>0: cc[m].add(f"{'/'.join(src) or '?'} => {'/'.join(dst) or '?'} (node '{x['name']}')")
    for m in sorted(cc): P(f"clip {m}: "+" ;; ".join(sorted(cc[m])))
    P("\n## 3. ALL EXE ACTION NAMES\n"+", ".join(f"{k} {z}" for k,z in sorted(ac.items())))
    P("\n## 4. CALL TABLE (callID | group R index (record id) | bone | pos | efx | colour slots | clips@frame)")
    idl=collections.defaultdict(list)
    for t in tb.trails: idl[(t.blockID,t.recordID)].append(t.trailID)
    used=collections.Counter(); known=set()
    for gi,g in enumerate(tb.groups):
        for ri,r in enumerate(g.records):
            ids=idl.get((gi,ri),[]); known|=set(ids); ps=[short(p) for p in r.packed_path if p]
            for p in ps: used[p]+=1
            P(f"{','.join(map(str,ids)) or '-'} | G{g.groupID} R{ri} (id{r.recordID}) | {r.boneID} | {tuple(round(q,1) for q in r.position)} | {' + '.join(ps) or '(empty)'} | {cols(r)} | "+("; ".join(f"{i}: "+" ".join("%d@%g"%c for c in ev[i]) for i in ids if i in ev) or "no clip calls it"))
    P("\n## 5. Calls in clips that this table does not have (id: clips)")
    for i in sorted(set(ev)-known): P(f"{i}: "+" ".join("%d@%g"%c for c in ev[i]))
    P("\n## 6. Per clip timeline (clip, length, calls that hit this table)")
    pc=collections.defaultdict(list)
    for i in ev:
        if i in known:
            for c,t in ev[i]: pc[c].append((t,i))
    for c in sorted(pc): P(f"{c} ({fr[c]} fr){' ['+'; '.join(cc[c])[:140]+']' if c in cc else ''}: "+" ".join("%g:%d"%q for q in sorted(pc[c])))
    P("\n## 7. SHELLS (projectiles/explosions, hm/wp/wpNN/shell/data/*.shlp): slot table[group,record] -> efx ; children")
    sd=sorted(glob.glob(rf"{G}\hm\wp\wp{n}\shell\data\*.shlp"))
    if cls=="lbg" and not sd: P("(no own shells folder: LBG shots use hm/wp/wp12/shell/data, see section 7 of wp12_hbg.txt; lbg_gatling_* there are LBG-only)")
    for p in sd:
        try: x=shell(p)
        except Exception as e: P(f"{os.path.basename(p)}: PARSE FAIL {e!r}"); continue
        q=[]
        for k,e,ix in x["slots"]:
            try: t=rid(tab(G+"\\"+e+".epv3"),*ix) if ix else None
            except FileNotFoundError: t="table missing"
            q.append(f"{k} {os.path.basename(e.replace(chr(92),'/'))}{list(ix) if ix else '[?]'} -> {t}")
            for z in t or []:
                if isinstance(t,list): used[z]+=1
        P(f"{os.path.basename(p)[:-5]}: "+("; ".join(q) or "no effect slots")+(f" ; children {x['children']}" if x["children"] else "")+(f" ; model {x['mod']}" if x["mod"] else ""))
    P("\n## 8. OTHER CLASS TABLES (evwp 0x6C number) vs main: changed records")
    key={(g.groupID,i):r for g in tb.groups for i,r in enumerate(g.records)}
    for p in sorted(glob.glob(rf"{G}\wp\{cls}\epv\*.epv3")+(glob.glob(rf"{G}\wp\mus\epv\*.epv3") if cls=="rod" else [])):
        if p==main: continue
        t=tab(p); P("### "+os.path.basename(p)); mus="mus" in os.path.basename(p)
        tw=[os.path.basename(e)[:-5] for e in glob.glob(rf"{G}\wp\{'mus' if mus else cls}\**\*.evwp",recursive=True) if str(struct.unpack_from("<i",open(e,"rb").read(),0x6C)[0])==str(int(re.search(r"_(\d+)\.epv3",p)[1]) if re.search(r"_\d+\.epv3",p) else 0)]
        P("weapons whose .evwp 0x6C picks it: "+" ".join(tw))
        for g in t.groups:
            for i,r in enumerate(g.records):
                a=[short(z) for z in r.packed_path if z]; k=None if mus else key.get((g.groupID,i)); b=[short(z) for z in k.packed_path if z] if k else None
                if b!=a or cols(k)!=cols(r): P(f"G{g.groupID} R{i} bone {r.boneID}: {b} -> {a} {cols(r)}")
                for z in a: used[z]+=1
    P("\n## 9. LOCAL WEAPON TABLES (wp/<class>/<id>/epv)")
    for p in sorted(glob.glob(rf"{G}\wp\{cls}\*\epv\*.epv3")+(glob.glob(rf"{G}\wp\mus\*\epv\*.epv3") if cls=="rod" else [])):
        t=tab(p); P("### "+os.path.basename(p))
        for g in t.groups:
            for i,r in enumerate(g.records):
                a=[short(z) for z in r.packed_path if z]; P(f"G{g.groupID} R{i} bone {r.boneID}: {a} {cols(r)}")
    P("\n## 10. EFFECT FILES used by the tables/shells above (weapon-specific ones; shared cm/ files are listed by name only)")
    P("shared: "+", ".join(sorted(z for z in used if not z.startswith("wp"))))
    for z in sorted(z for z in used if z.startswith("wp")): P(f"\n### {z} (used by {used[z]} records)"); P(efx(z))
    P("\n## 11. WHICH PART OF A FILE EACH RECORD PLAYS (EFXSubIndex = bit mask of entry lists stored in the efx; -1 = no bit given)")
    tabs=[main]+[p for p in sorted(glob.glob(rf"{G}\wp\{cls}\epv\*.epv3")+glob.glob(rf"{G}\wp\{cls}\*\epv\*.epv3")+(glob.glob(rf"{G}\wp\mus\**\*.epv3",recursive=True) if cls=="rod" else [])) if p!=main]; lists={}
    for p in tabs:
        for g in tab(p).groups:
            for i,r in enumerate(g.records):
                sub=r.parameterBlock1.EFXSubIndex+r.parameterBlock1.EFXSubIndex2
                q=[(short(z),sub[k]) for k,z in enumerate(r.packed_path[:4]) if z and short(z).startswith("wp")]
                for z,_ in q:
                    if z not in lists:
                        try:
                            d=efx_deep.load(G+"\\vfx\\efx\\"+z.replace("/","\\")+".efx"); lists[z]=[(x["type"],[d["entries"][e]["label"] for e in x["entries"] if e<len(d["entries"])]) for x in d["subselect"]]
                        except Exception: lists[z]=None
                q=[(z,b) for z,b in q if lists[z] or b not in(-1,0)]
                if q: P(f"{os.path.basename(p)[:-5]} G{g.groupID} R{i}: "+"; ".join(f"{z} bit {b}" for z,b in q))
    for z in sorted(lists):
        if lists[z]: P(f"lists in {z}: "+" | ".join(f"bit {b}: {', '.join(e)}" for b,e in lists[z]))
    extra=[]
    for d in (f"wp/wp{n}*",f"wp_TU/wp{n}*")+(("wp/wbc","wp/bgn_ex") if cls in("hbg","lbg") else ()):
        for q in glob.glob(G+"/vfx/efx/"+d+"/*.efx"):
            z=os.path.relpath(q,G+"/vfx/efx").replace("\\","/")[:-4]
            if z not in used: extra.append(z)
    P("\nfiles in the weapon's effect folders that no table above uses: "+", ".join(extra))
    open(rf"{OUT}\wp{n}_{cls}.txt","w",encoding="utf-8").write("\n".join(F)); print(n,cls,len("\n".join(F)),len(used))
os.makedirs(OUT,exist_ok=True)
for a in W:
    if not ONLY or a[0] in ONLY: run(*a)
