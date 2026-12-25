"""report.py <zip> <out> <md5 at the start> <seconds> : one sheet stamped with the zip's name and md5, and the verdict."""
import hashlib, os, re, sys
from PIL import Image, ImageDraw, ImageFont
Z, O, md5, sec = sys.argv[1:]; read = lambda n: open('%s/log/%s.log' % (O, n), errors='replace').read(); code = lambda n: int(open('%s/log/%s.exit' % (O, n)).read()); R = []
last = lambda n: ([x for x in read(n).strip().split('\n') if x.strip()] or ['no output'])[-1]
R.append(('Mod rules (mod_verify --strict-evhl)', code('rules') == 0, last('rules'))); R.append(('No face point on the root bone', code('root') == 0, last('root')))
R.append(('Eyes fully hidden when closed', code('eyes') == 0, next((x for x in read('eyes').split('\n') if x.startswith('CLOSED EYES')), last('eyes'))))
SHEETS = [('views', 'views.png', 'Standing'), ('faces', 'faces.png', 'Face shapes'), ('blink', '_blink/peak.png', 'Real blink at Blink strength 100 / 270 / 450 %'), ('gaze', 'gaze.png', 'Looking around'), ('motion', 'motion.png', 'Real hunter motions with physics')]
for n, f, t in SHEETS: R.append(('Pictures: ' + t, None if code(n) == 3 else code(n) == 0 and os.path.exists(O + '/' + f), last(n) if code(n) else next((x for x in read(n).split('\n') if x.startswith('LOWEST')), 'made')))
same = hashlib.md5(open(Z, 'rb').read()).hexdigest() == md5; R.append(('Zip unchanged during the check', same, md5)); verdict = 'FAIL' if any(r[1] is False for r in R) else 'INCOMPLETE' if any(r[1] is None for r in R) else 'PASS'; ok = verdict == 'PASS'; WORD = {True: 'ok', False: 'FAIL', None: 'SKIP'}
try: F = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s); F(10)
except OSError: F = ImageFont.load_default
W = 1860; parts = []
for n, f, t in SHEETS:
    if os.path.exists(O + '/' + f): im = Image.open(O + '/' + f).convert('RGB'); parts.append((t, im.resize((W, round(im.height * W / im.width)), Image.LANCZOS)))
head = 60 + 28 * len(R) + 20; S = Image.new('RGB', (W, head + sum(p.height + 40 for _, p in parts)), 'white'); d = ImageDraw.Draw(S); d.text((12, 10), '%s   %s   md5 %s' % (verdict, os.path.basename(Z), md5), (0, 110, 40) if ok else (200, 0, 0), F(26)); y = 56
for n, g, x in R: d.text((12, y), '%s  %s: %s' % (WORD[g], n, x[:150]), (30, 30, 30) if g else (200, 0, 0), F(17)); y += 28
y = head
for t, p in parts: d.text((12, y + 6), t, (0, 0, 0), F(22)); S.paste(p, (0, y + 40)); y += p.height + 40
S.save(O + '/final_check.jpg', quality=88); txt = '\n'.join('%s  %s: %s' % (WORD[g].ljust(4), n, x) for n, g, x in R); txt = 'FINAL CHECK %s  %s  md5 %s  (%s s)\n%s\n' % (verdict, os.path.basename(Z), md5, sec, txt); open(O + '/final_check.txt', 'w').write(txt); print(txt); sys.exit({'PASS': 0, 'FAIL': 1, 'INCOMPLETE': 3}[verdict])
