"""Chisa (Wuthering Waves) on Demonlord.
Every number and name that belongs to this character is in this file; the steps are shared."""
import numpy as np
ZIP = 'Chisa (Demonlord HelmFace)_test.zip'
ARMOR = 'pl126_0000'          # armor slot
TDIR = 'pl/chisa_wuwa'          # folder of her pictures inside the mod
T = 'T_R2T1QianXiaMd10011'
# game material -> (source materials, colour picture, normal picture, glow, see-through)
MAT = {'Ana_Hair': (['An_Hair'], 'Hair_BML', None, 5.5, 0), 'Ana_Bangs': (['An_Bangs'], 'Bangs_BML', None, 5.5, 0),
       'Ana_Up': (['An_Up'], 'Up_BML', 'Up_NM', 3.5, 0), 'Ana_SkinUp': ([], 'Up_BML', 'Up_NM', 5.5, 0),
       'Ana_Down': (['An_Down'], 'Down_BML', 'Down_NM', 3.5, 0), 'Ana_SkinDown': ([], 'Down_BML', 'Down_NM', 5.5, 0),
       'Ana_Sheer': (['An_Alpha'], 'Alpha_Soft_BML', 'Alpha_NM', 3.5, 1), 'Ana_Lining': (['An_Lining'], 'LINING', None, 3.5, 0),
       'Ana_Face': (['An_Face'], 'Face_BML', None, 5.5, 0), 'Ana_Eye': (['An_Eye'], 'Eye_BML', None, 5.5, 0)}
SHARE = {'Ana_SkinUp': 'Ana_Up', 'Ana_SkinDown': 'Ana_Down'}          # same picture files, own glow
INK = {'Ana_Hair': 'Ana_InkHair', 'Ana_Bangs': 'Ana_InkBangs', 'Ana_Up': 'Ana_InkUp', 'Ana_SkinUp': 'Ana_InkSkinUp', 'Ana_Down': 'Ana_InkDown', 'Ana_SkinDown': 'Ana_InkSkinDown', 'Ana_Face': 'Ana_InkFace'}
INKK = {'Ana_InkHair': .25, 'Ana_InkBangs': .25, 'Ana_InkUp': .23, 'Ana_InkSkinUp': .28, 'Ana_InkDown': .23, 'Ana_InkSkinDown': .28, 'Ana_InkFace': .28}
SKINSRC = {'An_Up': 'Up_BML', 'An_Down': 'Down_BML'}
# ---- source model ----
FACE_OBJECTS = ('R2T1QianXiaMd10011_LOD0_Face',)
def source_material(n): return {'MHW_Cloth_InnerLining': 'Lining', 'MHW_OutBody': 'Ink', 'MHW_OutHair': 'Ink', 'MHW_OutFace': 'InkFace'}.get(n, n.replace('MI_R2T1QianXiaMd10011', ''))
ROOT, NECK = 'Bip001Pelvis', 'Bip001Neck'
BONES = {'Bip001Pelvis': 'Hips', 'Bip001Spine': 'Spine', 'Bip001Spine1': 'Chest', 'Bip001Spine2': '上半身3', 'Bip001Neck': 'Neck', 'Bip001Head': 'Head'}
for s, en in (('L', 'Left'), ('R', 'Right')):
    for a, b in (('Clavicle', 'shoulder'), ('UpperArm', 'arm'), ('Forearm', 'elbow'), ('Hand', 'wrist'), ('Thigh', 'leg'), ('Calf', 'knee'), ('Foot', 'ankle'), ('Toe0', 'toe')): BONES['Bip001%s%s' % (s, a)] = en + ' ' + b
    for k, (fn, b0) in enumerate((('Thumb', 0), ('IndexFinger', 1), ('MiddleFinger', 1), ('RingFinger', 1), ('LittleFinger', 1))):
        for j, suf in enumerate(('', '1', '2')): BONES['Bip001%sFinger%d%s' % (s, k, suf)] = '%s%d_%s' % (fn, b0 + j, s)
# ---- cloth and hair chains: chain(name, all joints, which to keep, parent). FOLD = bones that melt into another one, SPLIT = shared between two ----
def chains(chain, FOLD, SPLIT):
    H_ = lambda s, *n: ['Bone_Hair%03d_%s' % (i, s) for i in n]; P_ = lambda s, *n: ['Bone_Piao%03d_%s' % (i, s) for i in n]
    HD, SP2, PEL = 'Bip001Head', 'Bip001Spine2', 'Bip001Pelvis'
    chain('bang_R1', H_('R', 7, 8, 9, 10), (0, 2), HD); chain('bang_R2', H_('R', 4, 5, 6), (0, 2), HD); chain('bang_R3', H_('R', 1, 2, 3), (0, 2), HD)
    chain('bang_M1', H_('M', 1, 2, 3), (0, 2), HD); chain('bang_M2', H_('M', 4, 5, 6), (0, 2), HD); chain('bang_L1', H_('L', 1, 2, 3), (0, 2), HD)
    chain('bang_L2', H_('L', 11, 12, 13, 14), (0, 2), HD); chain('bang_L3', H_('L', 15, 16, 17), (0, 2), HD)
    for s in 'LR':
        chain('hairS_%s' % s, H_(s, 21, 22, 23, 24, 25, 26), (0, 2, 4), HD); chain('hairF_%s' % s, H_(s, 31, 32, 33, 34, 35), (0, 2, 4), HD)
        for k, br in enumerate(((61, 62, 63, 64, 96), (53, 54, 55, 56, 97), (85, 86, 87, 88, 92), (73, 74, 75, 76, 95))): chain('hairL_%s%d' % (s, k), H_(s, *br), (0, 2, 4), HD)
        for a_, b_ in (((53, 54, 55, 56, 97), (57, 58, 59, 60, 91)), ((85, 86, 87, 88, 92), (77, 78, 79, 80, 94)), ((73, 74, 75, 76, 95), (81, 82, 83, 84, 93))):          # neighbour strands share joints (id budget)
            for x, y in zip(H_(s, *b_), H_(s, *a_)): FOLD[x] = y
        for b in H_(s, 50, 51, 52, 70, 71, 72): FOLD[b] = HD                   # back-hair fork roots stay on the head
    chain('hairF2_L', H_('L', 41, 42, 43, 44, 45, 46, 47, 98), (0, 2, 4, 6), HD)
    chain('rib_1', P_('R', 61, 62), (0, 1), HD); FOLD['Bone_Piao063_R'] = 'Bone_Piao061_R'; FOLD['Bone_Piao064_R'] = 'Bone_Piao062_R'; chain('rib_3', P_('R', 65, 66, 67), (0, 2), HD); chain('rib_4', P_('R', 68, 69, 70), (0, 2), HD)
    for s in 'LR':
        chain('breast_' + s, ['Bone_Chest001_' + s, 'Bone_Chest002_' + s], (0, 1), SP2)
        for k in (0, 1, 2, 3): chain('skA_%s%d' % (s, k), ['Bone_Skirt%03d_%s' % (10 * k + j, s) for j in (1, 2, 3, 4)], (0, 1, 2, 3), PEL)
        chain('coatS_' + s, P_(s, 11, 12, 13, 14, 15), (0, 2, 4), SP2)
        for b in P_(s, 71, 72, 73): FOLD[b] = 'Bone_Piao014_' + s
        chain('coatB_' + s, P_(s, 21, 22, 23, 24, 25), (0, 2, 4), SP2); chain('coatF_' + s, P_(s, 1, 2, 3, 4, 5), (0, 2, 4), SP2)
        chain('slv_' + s, P_(s, 56, 57), (0, 1), 'Bip001%sForearm' % s); chain('col_' + s, P_(s, 37, 38, 39), (0, 2), 'Bip001%sClavicle' % s)
        chain('tie2_' + s, P_(s, 48, 49), (0, 1), SP2)
    chain('coatB_M', P_('M', 1, 2, 3, 4, 5), (0, 2, 4), SP2); chain('col_M', P_('M', 37, 38, 39), (0, 2), SP2); chain('tie_M', P_('M', 42, 43, 44), (0, 2), SP2)
    chain('strap', P_('R', 26, 27, 28), (0, 2), 'Bip001Spine')
    for s, en in (('L', 'L'), ('R', 'R')):
        for h in ('F', 'B'): SPLIT['Bip001_%s_Elbow_%s' % (s, h)] = ('Bip001%sForearm' % s, 'Bip001%sUpperArm' % s); SPLIT['Bip001_%s_Knee_%s' % (s, h)] = ('Bip001%sCalf' % s, 'Bip001%sThigh' % s)
        for h in ('M', 'F', 'B'): SPLIT['Bip001_Leg_%s_%s' % (s, h)] = ('Bip001%sThigh' % s, 'Bip001Pelvis')

WAIST = ('skA',)          # chains with these names go in the waist piece
LIFT = ()                    # long trains to lift off the floor
# ---- physics per material: (gravity, drag, follow, pull to rest, bend limit, joint radius), root = first joint limit, oval = joints with an oval limit ----
PHYSICS = [
    ('bang_', (-120, 0.5, 0.2, 0.2, 10, 0.6), dict(root=8)),
    ('hairS_', (-140, 0.42, 0.45, 0.14, 18, 1.0), dict(root=12, oval=2)),
    ('hairF2_', (-140, 0.42, 0.45, 0.14, 18, 1.0), dict(root=12, oval=2)),
    ('hairF_', (-140, 0.42, 0.45, 0.14, 18, 1.0), dict(root=12, oval=2)),
    ('hairL_', (-160, 0.42, 0.45, 0.12, 20, 1.2), dict(root=10, oval=2)),
    ('rib_', (-250, 0.45, 0.05, 0.14, 15, 0.8), dict()),
    ('breast_', (0, 0.14, 0.0, 0.06, 12, 1.5), dict()),
    ('skA_', (-200, 0.28, -0.1, 0.06, 50, 2.0), dict(root=25)),
    ('coatS_', (-350, 0.5, 0.05, 0.08, 22, 1.8), dict(root=10)),
    ('coatB_', (-350, 0.5, 0.05, 0.08, 22, 1.8), dict(root=10)),
    ('coatF_', (-350, 0.5, 0.05, 0.08, 22, 1.5), dict(root=10)),
    ('slv_', (-250, 0.5, 0.05, 0.1, 18, 1.2), dict(root=12)),
    ('col_', (-300, 0.6, 0.05, 0.15, 12, 1.2), dict(root=6)),
    ('tie', (-400, 0.5, 0.05, 0.08, 25, 1.0), dict()),
    ('strap', (-700, 0.55, 0.08, 0.08, 18, 1.2), dict()),
]
# ---- face ----
EYE_BONES = None          # irises that are part of the face mesh are found by these bones; None = the eyes have their own material
SPLIT_WHITES = True          # True: the eye mesh holds the whites too, keep them still
EYE_SHARE = .3                # how much the irises follow the game's eye bones
EYE_FORWARD = .003          # metres
WINK = 1.                  # closed shape strength (fix 2026-12-24)
IRIS_BACK = .004              # metres the irises move back while closing (fix 2026-12-24)
def mouth_inside(u, v): return (u > .3) & (u < .7) & (v < .38)
def face_keys(D, left):          # D('name') = how her own shape moves the face, left = 1 on her left side
    return {'ウィンク２': D('E_Close') * left, 'ｳｨﾝｸ２右': D('E_Close') * (1 - left), 'びっくり': D('E_Stare'), 'じと目': D('E_Insipid'), '下瞼上げ': D('E_Focus'), 'あ': D('Aa') * 1.5, 'う': D('U') * 1.5,
            '口角上げ左': D('M_Smile_L') * 1.6, '口角上げ右': D('M_Smile_R') * 1.6, '口角下げ左': D('M_Ennui_L') * 1.6, '口角下げ右': D('M_Ennui_R') * 1.6, '口横広げ': D('I') * 1.5, '口横狭く': D('M_O') * .35,
            '上': D('B_Up_Add'), '下': D('B_Down_Add'), '困る': D('B_Sad'), '怒り': D('B_Anger')}

