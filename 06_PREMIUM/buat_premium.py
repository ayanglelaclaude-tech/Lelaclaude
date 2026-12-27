"""Video premium Hydra Fresh Tinted Moisturiser (9:16), dirender bingkai demi bingkai."""
import os, subprocess, tempfile, glob, random, math, struct, wave
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops, ImageEnhance
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A, OUT = f"{ROOT}/06_PREMIUM/aset", f"{ROOT}/06_PREMIUM/Hydra_Premium_02.mp4"
W, H, FPS = 1080, 1920, 30
GOLD, CREAM = (232, 196, 126), (250, 241, 228)
SANS = "/usr/share/fonts/opentype/inter/Inter-{}.otf"

def serif(size, w=600, italic=False):
    f = ImageFont.truetype(f"{A}/Playfair{'-Italic' if italic else ''}.ttf", size)
    f.set_variation_by_axes([w]); return f
def sans(size, w="Medium"): return ImageFont.truetype(SANS.format(w), size)
def clamp(x): return max(0.0, min(1.0, x))
def ease(x): return 1 - (1 - clamp(x)) ** 3

# latar maroon bercahaya
def latar():
    im = Image.new("RGB", (W, H), (34, 6, 14))
    glow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(glow).ellipse([-150, 420, W + 150, 1560], fill=255)
    return Image.composite(Image.new("RGB", (W, H), (112, 24, 40)), im, glow.filter(ImageFilter.GaussianBlur(220)))
BG = latar()
random.seed(7)
DUST = [(random.random() * W, random.random() * H, random.uniform(1.5, 4.5), random.uniform(12, 45), random.random() * 6) for _ in range(70)]

def debu(t):
    """Lapisan kandungan lutsinar. Latar dan debu emas ditambah semasa render."""
    return Image.new("RGBA", (W, H))

def latar_debu(t):
    im = BG.copy().convert("RGBA"); l = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(l)
    for x, y, r, v, p in DUST:
        yy = (y - v * t) % H; a = int(60 + 70 * math.sin(t * 2 + p))
        d.ellipse([x - r, yy - r, x + r, yy + r], fill=(*GOLD, max(a, 0)))
    im.alpha_composite(l); return im

def teks(im, text, y, font, fill=CREAM, p=1.0, spacing=0):
    """Teks tengah, naik sambil muncul. p = 0..1"""
    if p <= 0: return
    l = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(l)
    yy = y + (1 - ease(p)) * 40
    if spacing:
        total = sum(d.textlength(c, font=font) + spacing for c in text) - spacing; x = W / 2 - total / 2
        for c in text:
            d.text((x, yy), c, font=font, fill=(*fill, 255), anchor="lm"); x += d.textlength(c, font=font) + spacing
    else:
        d.text((W / 2, yy), text, font=font, fill=(*fill, 255), anchor="mm")
    l.putalpha(l.getchannel("A").point(lambda v: int(v * ease(p))))
    im.alpha_composite(l)

def garis(im, y, p, w=260):
    half = w / 2 * ease(p)
    if half > 1: ImageDraw.Draw(im).line([W / 2 - half, y, W / 2 + half, y], fill=GOLD, width=3)

JAR = Image.open(f"{A}/jar.png").convert("RGBA")
def jar(im, cy, width, t, sweep=None):
    j = JAR.resize((int(width), int(JAR.height * width / JAR.width)), Image.LANCZOS)
    x, y = int(W / 2 - j.width / 2), int(cy - j.height / 2 + math.sin(t * 1.6) * 8)
    sh = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(sh)
    base = y + j.height
    d.ellipse([x + 20, base - 45, x + j.width - 20, base + 45], fill=(0, 0, 0, 170))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(30)))
    if sweep is not None and 0 < sweep < 1:  # kilauan merentas jar
        m = Image.new("L", j.size, 0); sx = -250 + sweep * (j.width + 500)
        ImageDraw.Draw(m).polygon([(sx, 0), (sx + 90, 0), (sx - 80, j.height), (sx - 170, j.height)], fill=150)
        m = ImageChops.multiply(m.filter(ImageFilter.GaussianBlur(28)), j.getchannel("A"))
        j = Image.composite(Image.new("RGBA", j.size, (255, 250, 235, 255)), j, m)
    im.alpha_composite(j, (x, y))

# bingkai gerbang untuk klip muka
AW, AH, AX, AY = 860, 1180, 110, 190
def gerbang(w, h, grow=0):
    s = 2; m = Image.new("L", ((w + 2 * grow) * s, (h + 2 * grow) * s), 0); d = ImageDraw.Draw(m)
    mw, mh = m.size
    d.ellipse([0, 0, mw - 1, mw - 1], fill=255); d.rounded_rectangle([0, mw // 2, mw - 1, mh - 1], 40 * s, fill=255)
    d.rectangle([0, mw // 2, mw - 1, mh - 100], fill=255)
    return m.resize((w + 2 * grow, h + 2 * grow), Image.LANCZOS)
MASK = gerbang(AW, AH)
RING = Image.new("L", (W, H), 0)
RING.paste(gerbang(AW, AH, 22), (AX - 22, AY - 22))
inner = Image.new("L", (W, H), 0); inner.paste(gerbang(AW, AH, 19), (AX - 19, AY - 19))
RING = ImageChops.subtract(RING, inner)

def bingkai(im, frame, k):
    z = 1.0 + 0.07 * k
    f = frame.resize((int(AW * z), int(AH * z)), Image.LANCZOS)
    ox, oy = (f.width - AW) // 2, (f.height - AH) // 2
    f = f.crop((ox, oy, ox + AW, oy + AH))
    f = ImageEnhance.Contrast(f).enhance(1.06)
    im.paste(f, (AX, AY), MASK)
    im.paste(Image.new("RGB", (W, H), GOLD), (0, 0), RING)

def klip(folder, start, take):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(start), "-t", str(take), "-i", f"{A}/apply_hydra_v2.mp4", "-vf",
                    f"scale={AW}:{AH}:flags=lanczos,fps={FPS}", f"{folder}/%03d.png"], check=True)
    return [Image.open(p).convert("RGB") for p in sorted(glob.glob(f"{folder}/*.png"))]

def babak_hero(t, k):
    im = debu(t)
    teks(im, "HYDRA FRESH", 250, sans(38, "SemiBold"), GOLD, t / .5, spacing=14)
    teks(im, "Satu jar.", 420, serif(132), CREAM, (t - .25) / .5)
    teks(im, "Tiga kerja.", 575, serif(132, 500, True), GOLD, (t - .8) / .5)
    e = ease(t / 1.4)
    jar(im, 1200 + (1 - e) * 260, 700 + 90 * e + 30 * k, t, sweep=(t - 1.4) / 1.0)
    return im

def babak_ciri(no, tajuk, baris, frames):
    def f(t, k):
        im = debu(t)
        bingkai(im, frames[min(int(k * len(frames)), len(frames) - 1)], k)
        teks(im, no, 1455, sans(34, "SemiBold"), GOLD, t / .4, spacing=10)
        teks(im, tajuk, 1560, serif(120), CREAM, (t - .15) / .45)
        garis(im, 1650, (t - .4) / .5)
        teks(im, baris, 1710, sans(42), CREAM, (t - .5) / .45)
        return im
    return f

def babak_bukti(t, k):
    im = debu(t)
    jar(im, 560, 560 + 30 * k, t, sweep=(t - .5) / 1.0)
    for i, (a, b) in enumerate([("Halal", "diperakui"), ("Diuji", "secara dermatologi"), ("Pingat Emas", "RISE 2023")]):
        p, y = (t - .15 - i * .35) / .45, 1040 + i * 230
        teks(im, a, y, serif(88), GOLD, p); teks(im, b, y + 82, sans(38), CREAM, p)
    return im

def babak_akhir(t, k):
    im = debu(t)
    teks(im, "Lembap. Tona. Lindung.", 300, serif(70, 500, True), GOLD, t / .5)
    jar(im, 800, 760 + 40 * k, t, sweep=(t - .7) / 1.0)
    teks(im, "Hydra Fresh", 1290, serif(118), CREAM, (t - .3) / .5)
    teks(im, "TINTED MOISTURISER SPF50+ PA++++", 1385, sans(34, "SemiBold"), CREAM, (t - .5) / .5, spacing=4)
    p = ease((t - .9) / .4)
    if p > 0:
        pulse = 1 + .025 * math.sin(t * 6); bw, bh = 640 * p * pulse, 124 * p * pulse
        ImageDraw.Draw(im).rounded_rectangle([W/2 - bw/2, 1520 - bh/2, W/2 + bw/2, 1520 + bh/2], bh / 2, fill=GOLD)
        teks(im, "Klik bakul kuning", 1520, sans(48, "Bold"), (52, 10, 20), (t - 1.1) / .3)
    return im

def zon_selamat(fg, t):
    """Kecilkan kandungan supaya berada dalam zon selamat TikTok/Reels (x 95-916, y 232-1437)."""
    k = .76; c = fg.crop((0, 165, W, 1750)).resize((int(W * k), int(1585 * k)), Image.LANCZOS)
    out = latar_debu(t); out.alpha_composite(c, (95, 232)); return out.convert("RGB")

def bunyi(BABAK, path):
    """Bunyi efek disintesis sendiri: whoosh peralihan, pop teks, chime pada ajakan beli."""
    sr = 44100; total = sum(d for _, d in BABAK); buf = [0.0] * int(sr * total); rnd = random.Random(1)
    def add(at, dur, fn, vol):
        i0 = int(at * sr)
        for n in range(int(dur * sr)):
            if 0 <= i0 + n < len(buf): buf[i0 + n] += vol * fn(n / sr)
    def nota(hz, decay): return lambda t: math.sin(2 * math.pi * hz * t) * math.exp(-t * decay) * min(1, t * 200)
    def pop(at): add(at, .15, lambda t: math.sin(2 * math.pi * (420 * t + 2200 * t * t)) * math.exp(-t * 28), .35)
    at = 0
    for i, (_, dur) in enumerate(BABAK):
        if i:
            last = [0.0]
            def whoosh(t):
                last[0] += (.03 + 1.4 * t) * (rnd.uniform(-1, 1) - last[0]); return last[0] * math.sin(math.pi * t / .35) ** 2
            add(at - .12, .35, whoosh, .5)
        pop(at + .22)
        if i == len(BABAK) - 1:
            for j, hz in enumerate((1046.5, 1318.5, 1568, 2093)): add(at + .15 + j * .09, 1.1, nota(hz, 3.5), .15)
            pop(at + 1.1); add(at + 1.2, .9, nota(1318.5, 5), .2)
        at += dur
    with wave.open(path, "wb") as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(sr)
        f.writeframes(b"".join(struct.pack("<h", int(max(-1, min(1, v)) * 30000)) for v in buf))

def render(BABAK, OUT):
    total = sum(d for _, d in BABAK)
    wav = tempfile.NamedTemporaryFile(suffix=".wav", delete=False).name; bunyi(BABAK, wav)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
        "-r", str(FPS), "-i", "-", "-stream_loop", "-1", "-i", glob.glob(f"{ROOT}/01_FINAL_10_VIDEO/01_*.mp4")[0],
        "-i", wav, "-filter_complex",
        f"[1:a]volume=0.35[m];[m][2:a]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-16:TP=-2,alimiter=limit=0.6:level=false,afade=t=out:st={total-0.8:.2f}:d=0.8[a]",
        "-map", "0:v", "-map", "[a]", "-ar", "44100", "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac",
        "-t", f"{total:.2f}", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
    prev = None
    for n, (fn, dur) in enumerate(BABAK):
        N = round(dur * FPS)
        for i in range(N):
            t = i / FPS
            fg = fn(t, i / N)
            im = zon_selamat(fg, t)
            if prev is not None and i < 10:  # peralihan: larut dengan kilat emas
                im = Image.blend(prev, im, (i + 1) / 10)
                im = Image.blend(im, Image.new("RGB", (W, H), GOLD), .35 * math.sin(math.pi * (i + 1) / 11))
            enc.stdin.write(im.tobytes())
        prev = im
    enc.stdin.close()
    assert enc.wait() == 0
    os.remove(wav)
    print(OUT, total)

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        c = []
        for i, (start, take) in enumerate([(0.0, 2.0), (1.8, 2.8), (4.8, 2.8), (12.65, 0.8)]):
            os.mkdir(f"{tmp}/{i}"); c.append(klip(f"{tmp}/{i}", start, take))
        BABAK = [(babak_hero, 3.2),
                 (babak_ciri("01", "Lembap", "Diperkaya Vitamin E", c[0]), 2.6),
                 (babak_ciri("02", "Tona", "Rupa bertona yang kemas", c[1]), 2.8),
                 (babak_ciri("03", "Lindung", "SPF50+ PA++++  ·  Iron Oxides", c[2]), 2.8),
                 (babak_ciri("SIAP", "Segar", "Sapu, ratakan, terus keluar.", c[3]), 2.0),
                 (babak_bukti, 2.4), (babak_akhir, 3.2)]
        render(BABAK, OUT)
