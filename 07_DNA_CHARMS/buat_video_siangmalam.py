"""Video Combo Siang & Malam, tema DNA CHARMS (krim dan emas), dengan bunyi efek.
Guna: python3 buat_video_siangmalam.py <klip_hydra.mp4> <klip_combo.mp4>"""
import glob, math, os, random, struct, subprocess, sys, tempfile, wave
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HYDRA, COMBO = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
OUT = f"{HERE}/SiangMalam_DNA_01.mp4"
FPS, CX = 30, 505
CREAM, GOLD, DARK, INK, WHITE = (250, 245, 238), (166, 124, 46), (110, 79, 20), (43, 35, 32), (255, 255, 255)

def serif(s):
    f = ImageFont.truetype(f"{ROOT}/06_PREMIUM/aset/Playfair.ttf", s); f.set_variation_by_name("Bold"); return f
def sans(s, w="Bold"):
    return ImageFont.truetype(f"/usr/share/fonts/opentype/inter/Inter-{w}.otf", s)
def ease(p):
    p = max(0, min(1, p)); return 1 - (1 - p) ** 3

# ---- lapisan teks (semua disemak dalam zon selamat: x 70-940, y 260-1440) ----
def layer(draw, box):
    assert box[0] >= 70 and box[2] <= 940 and box[1] >= 260 and box[3] <= 1440, box
    im = Image.new("RGBA", (1080, 1920)); draw(ImageDraw.Draw(im)); return im
def T(t, y, size, fill=WHITE, shadow=True, font=None):
    f = font or serif(size)
    box = ImageDraw.Draw(Image.new("L", (1, 1))).textbbox((CX, y), t, font=f, anchor="mm")
    im = layer(lambda d: d.text((CX, y), t, font=f, fill=fill, anchor="mm"), box)
    if shadow:
        sh = Image.new("RGBA", im.size)
        ImageDraw.Draw(sh).text((CX, y + 4), t, font=f, fill=(0, 0, 0, 235), anchor="mm")
        sh = sh.filter(ImageFilter.GaussianBlur(10)); base = Image.alpha_composite(sh, sh)
        im = Image.alpha_composite(base, im)
    return im
def P(t, y, size=42):
    f = sans(size); w = f.getlength(t) + 90; box = (CX - w / 2, y - size, CX + w / 2, y + size)
    def d_(d):
        d.rounded_rectangle(box, size, fill=GOLD); d.text((CX, y), t, font=f, fill=WHITE, anchor="mm")
    return layer(d_, box)

# ---- latar ----
def bingkai_klip(src, start, take, folder, geser):
    os.mkdir(folder)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(start), "-t", str(take + .2), "-i", src, "-vf",
        f"fps=30,crop=iw:ih*0.63:0:ih*0.37,scale=-2:1920:flags=lanczos,crop=1080:1920:(iw-1080)*{geser}:0,unsharp=5:5:0.6,eq=brightness=0.03:saturation=1.08",
        f"{folder}/%04d.jpg"], check=True)
    return sorted(glob.glob(f"{folder}/*.jpg"))

# lorekan gelap atas dan bawah supaya teks jelas
grad = Image.new("L", (1, 1920))
for y in range(1920):
    grad.putpixel((0, y), int(max(150 * max(0, 1 - y / 760), 150 * max(0, (y - 1150) / 500) if y < 1650 else 150)))
SHADE = Image.new("RGB", (1080, 1920), (30, 18, 4)); grad = grad.resize((1080, 1920))

def footage(files):
    def bg(t, k):
        im = Image.open(files[min(int(t * FPS), len(files) - 1)]).convert("RGB")
        return Image.composite(SHADE, im, grad)
    return bg

def kulit(malam):
    """Ilustrasi beranimasi: siang = sinar UV, malam = lembapan pada lapisan kulit."""
    random.seed(4)
    dots = [(random.randint(100, 910), random.randint(1150, 1390)) for _ in range(55)]
    def bg(t, k):
        im = Image.new("RGB", (1080, 1920), (38, 30, 52) if malam else CREAM); d = ImageDraw.Draw(im)
        if malam:
            d.ellipse([130, 620, 310, 800], fill=(246, 214, 140)); d.ellipse([185, 595, 365, 775], fill=(38, 30, 52))
            for i in range(14):
                x, y = 100 + (i * 263) % 830, 620 + (i * 97) % 300
                r = 4 + 3 * math.sin(t * 5 + i)
                d.ellipse([x - r, y - r, x + r, y + r], fill=(246, 214, 140))
            for i in range(6):
                x, y = 180 + i * 135, 760 + ((t * 260 + i * 90) % 280)
                d.polygon([(x, y - 34), (x - 17, y), (x + 17, y)], fill=(130, 200, 232))
                d.ellipse([x - 18, y - 14, x + 18, y + 22], fill=(130, 200, 232))
        else:
            d.ellipse([100, 590, 290, 780], fill=(244, 184, 60))
            for i in range(5):
                x = 240 + i * 150; g = ease((t - i * .08) / .7)
                x0, y0, x1, y1 = x - 90, 720, x - 90 + 150 * g, 720 + 300 * g
                d.line([(x0, y0), (x1, y1)], fill=(232, 160, 50), width=12)
                d.polygon([(x1 + 16, y1 + 32), (x1 - 26, y1 - 6), (x1 + 20, y1 - 26)], fill=(232, 160, 50))
        for y0, c in [(1050, (240, 190, 165)), (1130, (232, 160, 145)), (1300, (205, 115, 120))]:
            d.polygon([(70, 1420)] + [(x, y0 + 14 * math.sin(x / 45 + t * 2)) for x in range(70, 941, 10)] + [(940, 1420)], fill=c)
        for i, (x, y) in enumerate(dots):
            r = 11 + (3 * math.sin(t * 4 + i) if malam else 0)
            d.ellipse([x - r, y - r * .7, x + r, y + r * .7], fill=(190, 228, 245) if malam else (245, 205, 190))
        return im
    return bg

ic = Image.open(f"{HERE}/sijil_ikon.png").convert("RGB"); w, h = ic.size
ic = ic.crop((int(w * .26), int(h * .245), int(w * .74), int(h * .455)))   # ikon halal sahaja
ic = ic.resize((520, round(ic.height * 520 / ic.width)), Image.LANCZOS)
def halal(t, k):
    im = Image.new("RGB", (1080, 1920), CREAM)
    s = .85 + .15 * ease(t / .5); g = ic.resize((int(ic.width * s), int(ic.height * s)), Image.LANCZOS)
    im.paste(g, (CX - g.width // 2, 930 - g.height // 2)); return im

# ---- babak ----
tmp = tempfile.mkdtemp()
F = lambda n, src, ss, dur, geser=.5: footage(bingkai_klip(src, ss, dur, f"{tmp}/{n}", geser))  # geser: 0 kiri, 1 kanan
S = "whoosh"
# (latar, durasi, [(lapisan, mula)], bunyi masuk)
BABAK = [
 (F("a", COMBO, 27.2, 2.8, .12), 2.8, [(P("Combo Siang & Malam", 320), 0), (T("Siang lindung.", 450, 92), .1),
    (T("Malam lembapkan.", 565, 92), .6)], S),
 (kulit(False), 2.4, [(T("Siang, kulit terdedah", 360, 66, INK, False), 0), (T("kepada sinar UV.", 450, 66, INK, False), .25),
    (T("Ilustrasi", 1400, 34, INK, False, sans(34)), 0)], "sinar"),
 (F("b", HYDRA, 8.2, 2.8), 2.8, [(P("Langkah siang", 320), 0), (T("Hydra Fresh", 450, 100), .15),
    (T("Pelembap berwarna", 1270, 62), .5), (T("SPF50+ PA++++", 1360, 78), .7)], "pop"),
 (F("c", HYDRA, 20.5, 2.6, .15), 2.6, [(P("Iron Oxides", 320), 0), (T("Bantu lindungi kulit", 450, 74), .15),
    (T("daripada cahaya nampak.", 545, 66), .4)], "ding"),
 (kulit(True), 2.4, [(T("Malam, masa untuk", 360, 70), 0), (T("melembapkan semula.", 455, 70), .25),
    (T("Ilustrasi", 1400, 34, WHITE, False, sans(34)), 0)], "malam"),
 (F("d", COMBO, 9.4, 2.4), 2.4, [(P("Langkah malam", 1150), 0), (T("Advance Night Spa", 1250, 82), .15),
    (T("Sapu sebelum tidur.", 1350, 62), .5)], "pop"),
 (F("e", COMBO, 39.4, 2.8, .2), 2.8, [(P("Niacinamide & Tripeptide", 320), 0), (T("Bantu cerahkan tona kulit", 450, 62), .15),
    (T("dan kurangkan garis halus.", 535, 62), .4)], "ding"),
 (halal, 2.2, [(T("Kedua-duanya", 420, 84, INK, False), 0), (T("diperakui halal.", 520, 84, DARK, False), .25)], "ding"),
 (F("f", COMBO, 14.4, 4.0, .12), 4.0, [(P("Hydra Fresh + Night Spa", 320), 0), (T("Rutin mudah,", 450, 86), .15),
    (T("siang dan malam.", 560, 86), .4), (P("Klik bakul kuning", 1340, 58), 1.1)], "chime"),
]

def bingkai(i, t):
    bg, dur, els, _ = BABAK[i]
    im = bg(t, t / dur)
    z = 1 + .03 * (t / dur) + .05 * (1 - ease(t / .25))          # zum masuk
    w, h = int(1080 * z), int(1920 * z)
    im = im.resize((w, h), Image.BILINEAR).crop(((w - 1080) // 2, (h - 1920) // 2, (w - 1080) // 2 + 1080, (h - 1920) // 2 + 1920))
    for n, (lay, mula) in enumerate(els):
        p = (t - mula) / .3
        if i == 0 and n < 2: p = 1                                # hook terus nampak pada bingkai pertama
        if p <= 0: continue
        e = ease(p); a = lay.getchannel("A").point(lambda v: int(v * e))
        im.paste(lay, (0, int((1 - e) * 40)), a)
    if i and t < .1:
        im = Image.blend(im, Image.new("RGB", im.size, (255, 244, 214)), .55 * (1 - t / .1))
    return im

# ---- bunyi (disintesis sendiri, tiada isu lesen) ----
SR = 44100
total = sum(b[1] for b in BABAK)
buf = [0.0] * int(SR * total + SR)
def add(at, dur, fn, vol):
    i0 = int(at * SR)
    for n in range(int(dur * SR)):
        if i0 + n < len(buf): buf[i0 + n] += vol * fn(n / SR)
rnd = random.Random(1)
def whoosh(at):
    last = [0.0]
    def f(t):
        a = .03 + .5 * (t / .35); last[0] += a * (rnd.uniform(-1, 1) - last[0]); return last[0] * math.sin(math.pi * t / .35) ** 2
    add(at - .12, .35, f, .55)
tone = lambda hz, decay: (lambda t: math.sin(2 * math.pi * hz * t) * math.exp(-t * decay) * min(1, t * 200))
def pop(at): add(at, .15, lambda t: math.sin(2 * math.pi * (420 * t + 2200 * t * t)) * math.exp(-t * 28), .4)
def ding(at):
    for hz, v in ((1318.5, .22), (2637, .07)): add(at, .9, tone(hz, 5), v)
def chime(at):
    for j, hz in enumerate((1046.5, 1318.5, 1568, 2093)): add(at + j * .09, 1.1, tone(hz, 3.5), .16)
at = 0
for i, (_, dur, els, sfx) in enumerate(BABAK):
    if i: whoosh(at)
    if sfx == "pop": pop(at + .18)
    if sfx == "ding": ding(at + .2)
    if sfx == "sinar":
        for j in range(5): add(at + j * .08, .25, tone(1800 + j * 220, 14), .1)
    if sfx == "malam":
        for j, hz in enumerate((784, 988, 1175)): add(at + .1 + j * .22, 1.0, tone(hz, 3), .12)
    if i == len(BABAK) - 1: chime(at + .15); pop(at + 1.1); ding(at + 1.2)
    at += dur
# alunan lembut di belakang
for c, chord in enumerate([(261.6, 329.6, 392), (220, 261.6, 329.6), (174.6, 220, 261.6), (196, 246.9, 293.7)] * 3):
    s = c * 2.4
    if s >= total: break
    d = min(2.5, total - s)
    for hz in chord: add(s, d, lambda t, hz=hz, d=d: math.sin(2 * math.pi * hz * t) * min(1, t * 3, (d - t) * 3), .022)
peak = max(map(abs, buf))
with wave.open(f"{tmp}/a.wav", "wb") as wf:
    wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
    wf.writeframes(b"".join(struct.pack("<h", int(v / peak * 29000)) for v in buf[:int(SR * total)]))

enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS),
    "-i", "-", "-i", f"{tmp}/a.wav", "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-pix_fmt", "yuv420p",
    "-af", "loudnorm=I=-16:TP=-1.5", "-ar", "44100", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", OUT],
    stdin=subprocess.PIPE)
for i, b in enumerate(BABAK):
    for n in range(round(b[1] * FPS)):
        enc.stdin.write(bingkai(i, n / FPS).tobytes())
enc.stdin.close(); assert enc.wait() == 0
print(OUT, round(total, 1))
