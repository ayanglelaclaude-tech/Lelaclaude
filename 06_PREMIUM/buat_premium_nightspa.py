"""Video premium Advance Night Spa (tema malam): gambar hero + babak produk CHARMS."""
import glob, os, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFilter
import buat_premium as P
from buat_premium import teks, garis, debu, ease, serif, sans, GOLD, CREAM

OUT = f"{P.ROOT}/06_PREMIUM/NightSpa_Premium_01.mp4"

# latar biru malam dengan bulan sabit
bg = Image.new("RGB", (1080, 1920), (7, 11, 30))
glow = Image.new("L", bg.size, 0); ImageDraw.Draw(glow).ellipse([-150, 520, 1230, 1600], fill=255)
bg = Image.composite(Image.new("RGB", bg.size, (38, 52, 108)), bg, glow.filter(ImageFilter.GaussianBlur(230)))
moon = Image.new("L", bg.size, 0); d = ImageDraw.Draw(moon)
d.ellipse([890, 70, 990, 170], fill=255); d.ellipse([860, 52, 960, 152], fill=0)
bg.paste(Image.new("RGB", bg.size, GOLD), (0, 0), moon.filter(ImageFilter.GaussianBlur(1)))
P.BG = bg

HERO = Image.open(f"{P.A}/nightspa_hero.jpg").convert("RGB")

def gambar(im, y, width, k):
    """Gambar hero dengan zum perlahan, tepi atas dan bawah larut ke latar."""
    h = int(HERO.height * width / HERO.width)
    z = 1 + .08 * k
    g = HERO.resize((int(width * z), int(h * z)), Image.LANCZOS)
    x0, y0 = (g.width - width) // 2, (g.height - h) // 2
    g = g.crop((x0, y0, x0 + width, y0 + h))
    m = Image.new("L", (width, h), 0)
    ImageDraw.Draw(m).rounded_rectangle([30, 60, width - 30, h - 60], 60, fill=255)
    im.paste(g, ((1080 - width) // 2, y), m.filter(ImageFilter.GaussianBlur(28)))

def hero(t, k):
    im = debu(t)
    gambar(im, 700 + int((1 - ease(t / 1.2)) * 120), 1080, k)
    teks(im, "ADVANCE NIGHT SPA", 270, sans(38, "SemiBold"), GOLD, t / .5, spacing=11)
    teks(im, "Malam ni,", 430, serif(128), CREAM, (t - .25) / .5)
    teks(im, "kulit pun rehat.", 585, serif(112, 500, True), GOLD, (t - .8) / .5)
    return im

def senarai(tajuk, isi):
    def f(t, k):
        im = debu(t)
        teks(im, tajuk, 320, sans(40, "SemiBold"), GOLD, t / .4, spacing=9)
        for i, (a, b) in enumerate(isi):
            p, y = (t - .2 - i * .45) / .45, 620 + i * 330
            teks(im, a, y, serif(104), CREAM, p); teks(im, b, y + 100, sans(44), GOLD, p)
            if i < len(isi) - 1: garis(im, y + 180, (t - .4 - i * .45) / .5, 240)
        return im
    return f

def akhir(t, k):
    im = debu(t)
    gambar(im, 330, 940, k)
    teks(im, "Rehat malam, segar esok.", 260, serif(64, 500, True), GOLD, t / .5)
    teks(im, "Advance Night Spa", 1450, serif(100), CREAM, (t - .3) / .5)
    teks(im, "SKIN REFINING  ·  ANTI-AGING NIGHT CREAM", 1540, sans(30, "SemiBold"), CREAM, (t - .5) / .5, spacing=3)
    p = ease((t - .9) / .4)
    if p > 0:
        bw, bh = 640 * p, 124 * p
        ImageDraw.Draw(im).rounded_rectangle([540 - bw/2, 1680 - bh/2, 540 + bw/2, 1680 + bh/2], bh / 2, fill=GOLD)
        teks(im, "Klik bakul kuning", 1680, sans(48, "Bold"), (10, 16, 42), (t - 1.1) / .3)
    return im

def klip(folder, nama):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{P.A}/ns_{nama}.mp4", f"{folder}/%03d.png"], check=True)
    return [Image.open(p).convert("RGB") for p in sorted(glob.glob(f"{folder}/*.png"))]

with tempfile.TemporaryDirectory() as tmp:
    c = {}
    for n in ("kotak", "buka", "sapu", "ratakan", "jar"):
        os.mkdir(f"{tmp}/{n}"); c[n] = klip(f"{tmp}/{n}", n)
    B = P.babak_ciri
    P.render([(hero, 3.4),
              (B("KENALI", "Night Spa", "Krim malam daripada CHARMS", c["kotak"]), 2.4),
              (B("TEKSTUR", "Krim", "Buka, ambil secukupnya.", c["buka"]), 1.6),
              (B("01", "Sapu", "Sapu sebelum tidur", c["sapu"]), 2.4),
              (B("02", "Ratakan", "Urut lembut sampai menyerap", c["ratakan"]), 2.4),
              (senarai("BAHAN UTAMA", [("Niacinamide", "bantu cerahkan tona kulit"), ("Tripeptide", "bantu kurangkan garis halus"),
                                       ("NMF Complex", "bantu kekalkan kelembapan")]), 3.6),
              (B("RUTIN MALAM", "Sebelum tidur", "Cuci  ·  Essence  ·  Night Spa", c["jar"]), 2.4),
              (akhir, 3.4)], OUT)
