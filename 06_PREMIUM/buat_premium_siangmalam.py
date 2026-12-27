"""Video premium Combo Siang & Malam: Hydra Fresh (siang) + Advance Night Spa (malam)."""
import glob, os, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFilter
import buat_premium as P
from buat_premium import teks, jar, debu, ease, serif, sans, GOLD, CREAM

OUT = f"{P.ROOT}/06_PREMIUM/SiangMalam_Premium_01.mp4"

def langit(dasar, cahaya, bulan):
    bg = Image.new("RGB", (1080, 1920), dasar)
    m = Image.new("L", bg.size, 0); ImageDraw.Draw(m).ellipse([-150, 420, 1230, 1600], fill=255)
    bg = Image.composite(Image.new("RGB", bg.size, cahaya), bg, m.filter(ImageFilter.GaussianBlur(220)))
    s = Image.new("L", bg.size, 0); d = ImageDraw.Draw(s)
    if bulan:
        d.ellipse([890, 70, 990, 170], fill=255); d.ellipse([860, 52, 960, 152], fill=0)
    else:  # matahari
        d.ellipse([900, 80, 980, 160], fill=255)
    bg.paste(Image.new("RGB", bg.size, GOLD), (0, 0), s.filter(ImageFilter.GaussianBlur(1)))
    return bg
SIANG = langit((34, 6, 14), (112, 24, 40), False)
MALAM = langit((7, 11, 30), (38, 52, 108), True)

def latar(bg, fn):
    def f(t, k):
        P.BG = bg
        return fn(t, k)
    return f

# dua produk dalam satu gambar, rata bawah
def muat(nama, lebar):
    g = Image.open(f"{P.A}/{nama}.png").convert("RGBA")
    return g.resize((lebar, round(g.height * lebar / g.width)), Image.LANCZOS)
a, b = muat("jar", 600), muat("nightspa", 600)
duo = Image.new("RGBA", (a.width + b.width + 30, max(a.height, b.height)))
duo.alpha_composite(a, (0, duo.height - a.height)); duo.alpha_composite(b, (a.width + 30, duo.height - b.height))
P.JAR = duo

def hero(t, k):
    im = debu(t)
    teks(im, "COMBO SIANG & MALAM", 270, sans(38, "SemiBold"), GOLD, t / .5, spacing=9)
    teks(im, "Siang lindung.", 430, serif(120), CREAM, (t - .25) / .5)
    teks(im, "Malam rehat.", 585, serif(120, 500, True), GOLD, (t - .8) / .5)
    e = ease(t / 1.4)
    jar(im, 1200 + (1 - e) * 260, 880 + 100 * e + 30 * k, t, sweep=(t - 1.4) / 1.0)
    return im

def ringkas(t, k):
    im = debu(t)
    jar(im, 600, 900 + 40 * k, t, sweep=(t - .5) / 1.0)
    for i, (x, y_) in enumerate([("Siang", "Hydra Fresh SPF50+ PA++++"), ("Malam", "Advance Night Spa")]):
        p, y = (t - .15 - i * .45) / .45, 1100 + i * 280
        teks(im, x, y, serif(118), GOLD, p); teks(im, y_, y + 108, sans(44), CREAM, p)
    return im

def akhir(t, k):
    im = debu(t)
    teks(im, "Rutin ringkas, siang dan malam.", 300, serif(58, 500, True), GOLD, t / .5)
    jar(im, 800, 940 + 40 * k, t, sweep=(t - .7) / 1.0)
    teks(im, "Siang & Malam", 1270, serif(112), CREAM, (t - .3) / .5)
    teks(im, "HYDRA FRESH  +  ADVANCE NIGHT SPA", 1370, sans(32, "SemiBold"), CREAM, (t - .5) / .5, spacing=3)
    p = ease((t - .9) / .4)
    if p > 0:
        bw, bh = 640 * p, 124 * p
        ImageDraw.Draw(im).rounded_rectangle([540 - bw/2, 1530 - bh/2, 540 + bw/2, 1530 + bh/2], bh / 2, fill=GOLD)
        teks(im, "Klik bakul kuning", 1530, sans(48, "Bold"), (52, 10, 20), (t - 1.1) / .3)
    return im

def klip(folder, nama, start=0, take=10):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(start), "-t", str(take), "-i", f"{P.A}/{nama}.mp4",
                    "-vf", "fps=30", f"{folder}/%03d.png"], check=True)
    return [Image.open(p).convert("RGB") for p in sorted(glob.glob(f"{folder}/*.png"))]

with tempfile.TemporaryDirectory() as tmp:
    c = []
    for i, args in enumerate([("apply_hydra_v2", 1.8, 2.8), ("apply_hydra_v2", 4.8, 2.8), ("ns_sapu",), ("ns_ratakan",)]):
        os.mkdir(f"{tmp}/{i}"); c.append(klip(f"{tmp}/{i}", *args))
    B = P.babak_ciri
    P.render([(latar(SIANG, hero), 3.4),
              (latar(SIANG, B("SIANG", "Sapu", "Hydra Fresh Tinted Moisturiser", c[0])), 2.6),
              (latar(SIANG, B("SIANG", "Lindung", "SPF50+ PA++++  ·  Iron Oxides", c[1])), 2.6),
              (latar(MALAM, B("MALAM", "Sapu", "Advance Night Spa sebelum tidur", c[2])), 2.4),
              (latar(MALAM, B("MALAM", "Rawat", "Niacinamide  ·  Tripeptide", c[3])), 2.6),
              (latar(MALAM, ringkas), 3.0),
              (latar(SIANG, akhir), 3.4)], OUT)
