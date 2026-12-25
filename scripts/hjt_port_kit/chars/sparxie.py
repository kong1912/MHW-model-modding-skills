"""Sparxie (Honkai: Star Rail) on Demonlord.
Every number and name that belongs to this character is in this file; the steps are shared."""
import numpy as np
ZIP = 'Sparxie (Demonlord HelmFace)_test.zip'
ARMOR = 'pl126_0000'          # armor slot
TDIR = 'pl/sparxie_hsr'          # folder of her pictures inside the mod
T = 'Avatar_Sparxie_00_'
# game material -> (source materials, colour picture, normal picture, glow, see-through)
MAT = {'Ana_Hair': (['An_Hair'], 'Hair_Color_BML', None, 5.5, 0),
       'Ana_Body': (['An_Body'], 'Body_Color_A_L_BML', None, 3.5, 0), 'Ana_SkinBody': ([], 'Body_Color_A_L_BML', None, 5.5, 0),
       'Ana_Sheer': (['An_Alpha'], 'Body_Color_A_L_Soft_BML', None, 3.5, 1), 'Ana_Lining': (['An_Lining'], 'LINING', None, 3.5, 0),
       'Ana_Face': (['An_Face'], 'Face_Color_BML', None, 5.5, 0), 'Ana_Eye': (['An_Eye'], 'Face_Color_BML', None, 5.5, 0)}
SKINSRC = {'An_Body': 'Body_Color_A_L_BML'}
SHARE = {'Ana_SkinBody': 'Ana_Body', 'Ana_Eye': 'Ana_Face'}          # same picture files, own glow
INK = {'Ana_Hair': 'Ana_InkHair', 'Ana_Body': 'Ana_InkBody', 'Ana_SkinBody': 'Ana_InkSkinBody', 'Ana_Face': 'Ana_InkFace'}
INKK = {'Ana_InkHair': .25, 'Ana_InkBody': .23, 'Ana_InkSkinBody': .28, 'Ana_InkFace': .28}
# ---- source model ----
FACE_OBJECTS = ('Face',)
def source_material(n): return {'MHW_Cloth_InnerLining': 'Lining', 'MHW_OutBody': 'Ink', 'MHW_OutHair': 'Ink', 'MHW_OutFace': 'InkFace', 'Sparxie_00_Mat_Body_D': 'Body', 'Sparxie_00_Mat_Body_S': 'Body', 'Sparxie_00_Mat_Body_Trans': 'Alpha', 'Sparxie_00_Mat_Hair': 'Hair', 'Sparxie_00_Mat_Face': 'Face'}.get(n, n)
ROOT, NECK = 'Root_M', 'Neck_M'
BONES = {'Root_M': 'Hips', 'Spine1_M': 'Spine', 'Spine2_M': 'Chest', 'Chest_M': '上半身3', 'Neck_M': 'Neck', 'Head_M': 'Head'}
for s, en in (('L', 'Left'), ('R', 'Right')):
    for a, b in (('Scapula', 'shoulder'), ('Shoulder', 'arm'), ('Elbow', 'elbow'), ('Wrist', 'wrist'), ('Hip', 'leg'), ('Knee', 'knee'), ('Ankle', 'ankle'), ('Toes', 'toe')): BONES['%s_%s' % (a, s)] = en + ' ' + b
    for k, (fn, b0, src_) in enumerate((('Thumb', 0, 'ThumbFinger'), ('IndexFinger', 1, 'IndexFinger'), ('MiddleFinger', 1, 'MiddleFinger'), ('RingFinger', 1, 'RingFinger'), ('LittleFinger', 1, 'PinkyFinger'))):
        for j in range(3): BONES['%s%d_%s' % (src_, j + 1, s)] = '%s%d_%s' % (fn, b0 + j, s)
# ---- cloth and hair chains: chain(name, all joints, which to keep, parent). FOLD = bones that melt into another one, SPLIT = shared between two ----
def chains(chain, FOLD, SPLIT):
    J_ = lambda p, *n: ['%s_%02d_JNT' % (p, i) for i in n]
    HD, SP1, SP2, PEL = 'Head_M', 'Spine1_M', 'Spine2_M', 'Root_M'
    # hair: twin tails, side locks (one root each side folded into the head), bangs, hat pendant, earring
    for s in 'RL': chain('tail_' + s, J_('HairB' + s, 0, 1, 2, 3, 4, 5, 6), (0, 1, 2, 3, 4, 5, 6), HD)
    FOLD['HairFR_00_JNT'] = HD; FOLD['HairFLb_00_JNT'] = HD; FOLD['hair_BM_00_JNT'] = HD
    chain('lockR_a', J_('HairFRa', 1, 2, 3), (0, 1, 2), HD)
    for k in 'bcdef': chain('lockR_' + k, J_('HairFR' + k, 1, 2), (0, 1), HD)
    chain('lockL_b', J_('HairFLb', 1, 2, 3), (0, 1, 2), HD); chain('lockL_a', J_('HairFLa', 1, 2), (0, 1), HD); chain('lockL_c', J_('HairFLc', 1, 2), (0, 1), HD)
    for k in 'abc': FOLD['HairFLc_02%s_01_JNT' % k] = 'HairFLc_02_JNT'
    chain('lockB_R', J_('HairFBR', 1, 2), (0, 1), HD)
    for k in 'abc': chain('bang_' + k, J_('HairFM' + k, 0, 1), (0, 1), HD)
    chain('hatp', J_('HatPendant_R', 0, 1), (0, 1), HD); chain('earr', J_('Earring_L', 0), (0,), HD)
    # body: chest, skirt (8 panels, the back-left one carries the bow), sleeves, collar flaps, back + front ribbons
    for s in 'RL': chain('breast_' + s, ['breast_' + s], (0,), 'Chest_M')
    for k in ('Right', 'Left', 'FrontRight', 'FrontLeft', 'Front', 'BackRight', 'Back'): chain('skirt_' + k, J_('skirt' + k, 1, 2, 3), (0, 1, 2), SP1)
    chain('skirt_BackLeft', J_('skirtBackLeft', 1, 2, 3) + J_('SkirtBow_BL', 0, 1), (0, 1, 2, 3, 4), SP1); FOLD['SkirtBowPartA_00_JNT'] = FOLD['SkirtBowPartB_00_JNT'] = 'SkirtBow_BL_00_JNT'
    for s in 'RL':
        chain('slvU_' + s, J_('ClothSecU' + s, 0, 1, 2, 3, 4, 5, 6, 7, 8), (0, 2, 4, 6, 8), 'Shoulder_' + s); FOLD['ClothSecPartU%s_01_JNT' % s] = 'ClothSecU%s_01_JNT' % s
        chain('slvD_' + s, J_('ClothSecD' + s, 0, 1, 2, 3, 4, 5, 6, 7, 8) + J_('ClothPendant_' + s, 0, 1, 2), (0, 2, 4, 6, 8, 10, 11), 'Elbow_' + s)
        chain('col_' + s, J_('Collar_B' + s, 0, 1), (0, 1), 'Scapula_' + s)
    chain('ribB', J_('RibbonBack', 1, 2), (0, 1), SP2); chain('rowR', J_('PendantRow_MR', 0, 1), (0, 1), SP2); chain('rowL', J_('PendantRow_ML', 0), (0,), SP2); chain('ribP', J_('PendantRibbon_B', 0, 1), (0, 1), SP2)
    chain('ribFA', J_('PendantRibbonA_FM', 0, 1, 2), (0, 1, 2), SP2); chain('ribFB', J_('PendantRibbonB_FM', 0, 1), (0, 1), SP2)

WAIST = ('skirt_',)          # chains with these names go in the waist piece
LIFT = ()                    # long trains to lift off the floor
# ---- physics per material: (gravity, drag, follow, pull to rest, bend limit, joint radius), root = first joint limit, oval = joints with an oval limit ----
PHYSICS = [
    ('bang_', (-120, 0.5, 0.2, 0.2, 10, 0.6), dict(root=8)),          # thin fringe: small sway
    ('tail_', (-160, 0.42, 0.45, 0.12, 20, 1.2), dict(root=10, oval=2)),          # long thick twin tails
    ('lock', (-140, 0.42, 0.45, 0.14, 18, 1.0), dict(root=12, oval=2)),          # short side locks
    ('hatp', (-300, 0.4, 0.1, 0.1, 25, 0.6), dict()),          # small hard charms on strings
    ('earr', (-300, 0.4, 0.1, 0.1, 25, 0.5), dict()),
    ('row', (-300, 0.4, 0.1, 0.1, 25, 0.6), dict()),
    ('breast_', (0, 0.14, 0.0, 0.06, 12, 1.5), dict()),
    ('skirt_', (-200, 0.3, -0.1, 0.08, 35, 2.0), dict(root=20)),          # short puffy cotton skirt
    ('slv', (-300, 0.5, 0.1, 0.1, 25, 1.8), dict(root=10)),          # wide hanging kimono sleeves
    ('col_', (-300, 0.6, 0.05, 0.15, 12, 1.2), dict(root=6)),          # stiff sailor collar flaps
    ('rib', (-250, 0.45, 0.05, 0.14, 15, 0.8), dict()),          # silk ribbons
]
# ---- face ----
EYE_BONES = 'eyeEnd_'          # irises that are part of the face mesh are found by these bones; None = the eyes have their own material
SPLIT_WHITES = False          # True: the eye mesh holds the whites too, keep them still
EYE_SHARE = .3                # how much the irises follow the game's eye bones
EYE_FORWARD = 0.          # metres
WINK = 1.25                  # closed shape strength (fix 2026-12-24)
IRIS_BACK = .004              # metres the irises move back while closing (fix 2026-12-24)
def mouth_inside(u, v): return np.zeros(len(u), bool)
def face_keys(D, left):          # D('name') = how her own shape moves the face, left = 1 on her left side
    return {'ウィンク２': D('Eye_Close02') * left, 'ｳｨﾝｸ２右': D('Eye_Close02') * (1 - left), 'びっくり': D('Eye_Surprise01'), 'じと目': D('Eye_Doubt01'), '下瞼上げ': D('Eye_Gentle01'), 'あ': D('Mouth_A'), 'う': D('Mouth_U'),
            '口角上げ左': D('Mouth_Smile01') * left, '口角上げ右': D('Mouth_Smile01') * (1 - left), '口角下げ左': D('Mouth_Down') * left, '口角下げ右': D('Mouth_Down') * (1 - left), '口横広げ': D('Mouth_I'), '口横狭く': D('Mouth_Narrow'),
            '上': D('Brow_Up'), '下': D('Brow_Down'), '困る': D('Brow_Trouble'), '怒り': D('Brow_Angry')}

