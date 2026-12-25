"""Pictures per game material: opaque ones full alpha, see-through ones keep their soft alpha, dark tinted outline pictures."""
import os, numpy as np, cfg
from PIL import Image
os.makedirs(cfg.TEX, exist_ok=True)
for k, (src, name, nm, glow, sheer) in cfg.MAT.items():
    if k in cfg.INKK: continue
    p = cfg.SRC_TEX + ('MHW_Cloth_InnerLining_BML.png' if name == 'LINING' else cfg.T + name + '.png'); a = np.array(Image.open(p).convert('RGBA'))
    if not sheer: a[..., 3] = 255
    im_ = Image.fromarray(a, 'RGBA'); S_ = max(im_.size); im_ = im_.resize((S_, S_), Image.LANCZOS) if im_.size[0] != im_.size[1] else im_; a = np.array(im_); im_.save(cfg.png(k)); print(k, a.shape, 'soft %.3f' % ((a[..., 3] > 0) & (a[..., 3] < 255)).mean())
    if k in cfg.INK:
        c = a[..., :3].astype(np.float32) / 255; lum = (c * [.299, .587, .114]).sum(-1, keepdims=True); sat = np.clip(lum + (c - lum) * 1.3, 0, 1); d = np.clip(np.clip(sat, 1e-4, 1) ** 1.35 * cfg.INKK[cfg.INK[k]], .015, .26)
        a[..., :3] = (d * 255 + .5).astype(np.uint8); a[..., 3] = 255; Image.fromarray(a, 'RGBA').resize((256, 256), Image.BOX).save(cfg.png(cfg.INK[k]))
