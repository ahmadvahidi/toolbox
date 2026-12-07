from PIL import Image, ImageDraw, ImageFont, ImageEnhance
import numpy as np
from pathlib import Path

S = Path('/opt/data/cache/scratch/pose-test')
W, HH = 1200, 1500
STRIP = 250
PH = HH - STRIP          # photo area height
PW = W - 470             # photo panel width
BG = (11, 12, 15)
ACC = (255, 206, 84)
WHITE = (244, 244, 246)
DIM = (158, 161, 168)

F = '/opt/data/workspace/deutsch-b2-brief/fonts/'
anton = lambda s: ImageFont.truetype(F+'Anton-Regular.ttf', s)
pmed = lambda s: ImageFont.truetype(F+'Poppins-Medium.ttf', s)
psemi = lambda s: ImageFont.truetype(F+'Poppins-SemiBold.ttf', s)
preg = lambda s: ImageFont.truetype(F+'Poppins-Regular.ttf', s)

canvas = Image.new('RGB', (W, HH), BG)
d = ImageDraw.Draw(canvas)

# ---------- photo panel: portrait reference ----------
hero = Image.open(S/'ref1-portrait.png').convert('RGB')
sc = max(PW/hero.width, PH/hero.height)
hero = hero.resize((round(hero.width*sc)+2, round(hero.height*sc)+2), Image.LANCZOS)
left = (hero.width-PW)//2
hero = hero.crop((left, 0, left+PW, PH))
hero = ImageEnhance.Color(hero).enhance(0.9)
hero = ImageEnhance.Contrast(hero).enhance(1.06)
a = np.asarray(hero).astype(np.float32)/255
lum = a.mean(2, keepdims=True)
a = a + np.clip(1-lum, 0, 1)**2*np.array([0.0, 0.012, 0.05]) + np.clip(lum, 0, 1)**2*np.array([0.05, 0.024, -0.022])
hero = Image.fromarray((np.clip(a, 0, 1)*255).astype(np.uint8))

vx = np.linspace(-1, 1, PW)[None, :]
vy = np.linspace(-1, 1, PH)[:, None]
vig = (1 - 0.38*(np.sqrt(vx**2+vy**2)/1.414)**2).clip(0.62, 1)
hero = Image.fromarray((np.asarray(hero).astype(np.float32)*vig[..., None]).astype(np.uint8))
canvas.paste(hero, (470, 0))

# thin gold hairline as the seam between text panel and photo
d.line([(470, 0), (470, PH)], fill=(255, 255, 255), width=1)

# ---------- left panel ----------
X = 56
d.text((X, 66), 'POSE STUDIO', font=psemi(30), fill=WHITE)
d.text((X, 104), 'for Gemini · ChatGPT · Grok', font=preg(17), fill=DIM)
d.line([(X, 146), (X+330, 146)], fill=(70, 72, 78), width=2)
d.text((X, 166), '3.1.0  ·  Chrome MV3  ·  no API key', font=pmed(15), fill=(120, 123, 130))

d.text((X, 300), 'PORTRAIT · COSTUME · POSE', font=psemi(17), fill=ACC)
lines = ['ONE', 'PROMPT.', 'ONE', 'CHARACTER.']
y = 344
for ln in lines:
    f = anton(78)
    d.text((X, y), ln, font=f, fill=WHITE)
    y += 84

y += 24
for ln in ['Realistic commercial photography,', '85 mm, soft natural light, 8K,',
           'one character — not a collage.']:
    d.text((X, y), ln, font=preg(18), fill=(212, 214, 218))
    y += 27

d.line([(X, 1130), (X+330, 1130)], fill=(70, 72, 78), width=2)
d.text((X, 1148), 'PICKED', font=psemi(14), fill=ACC)
for i, ln in enumerate(['f71f980dde3   portrait', 'SPR-0001   costume',
                        'full_single_P001_front   pose']):
    d.text((X, 1172 + i*24), ln, font=preg(15), fill=DIM)

# ---------- bottom strip: the three references ----------
d.rectangle([0, PH, W, HH], fill=(9, 10, 12))
d.line([(0, PH), (W, PH)], fill=(46, 48, 54), width=1)

refs = [('01  PORTRAIT', S/'ref1-portrait.png', 'the hero frame'),
        ('02  COSTUME', S/'ref2-costume.png', 'ivory frill knit · denim mini'),
        ('03  POSE', S/'ref3-pose.png', 'leaning-back sit · knee up')]
tw, th = 210, 170
for i, (label, path, sub) in enumerate(refs):
    x0 = 40 + i*(tw + 34)
    y0 = PH + 26
    im = Image.open(path).convert('RGB')
    sc = max(tw/im.width, th/im.height)
    im = im.resize((round(im.width*sc), round(im.height*sc)), Image.LANCZOS)
    im = im.crop(((im.width-tw)//2, (im.height-th)//2, (im.width-tw)//2+tw, (im.height-th)//2+th))
    canvas.paste(im, (x0, y0))
    d.rectangle([x0, y0, x0+tw-1, y0+th-1], outline=(74, 76, 82))
    d.text((x0, y0+th+12), label, font=psemi(14), fill=ACC)
    d.text((x0, y0+th+33), sub, font=preg(12), fill=DIM)

mx = 40 + 3*(tw + 34) + 26
d.text((mx, PH+36), '4,345 references', font=psemi(17), fill=WHITE)
for i, ln in enumerate(['1,499 portraits', '1,407 costumes', '1,439 poses',
                        '12 style presets', '60 per page']):
    d.text((mx, PH+68 + i*22), ln, font=preg(15), fill=DIM)
d.text((mx, PH+196), 'built & run 2026-12-07', font=preg(12), fill=(110, 112, 118))

# ---------- grain ----------
noise = np.random.default_rng(11).normal(0, 4.5, (HH, W, 1)).repeat(3, axis=2)
out = Image.fromarray(np.clip(np.asarray(canvas).astype(np.float32)+noise, 0, 255).astype(np.uint8))
out.save(S/'pose-studio-plate.png')
print(out.size)
