"""Video premium Concentrated Hydrating Essence. Guna gaya daripada buat_premium.py."""
import glob, os, subprocess, tempfile
from PIL import Image
import buat_premium as P
from buat_premium import teks, jar, debu, ease, serif, sans, GOLD, CREAM

P.JAR = Image.open(f"{P.A}/essence.png").convert("RGBA")
SRC = f"{P.ROOT}/05_HOOK_BAJU/aset/essence_pakai.mp4"
OUT = f"{P.ROOT}/06_PREMIUM/Essence_Premium_01.mp4"

def klip(folder, start, take):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(start), "-t", str(take), "-i", SRC, "-vf",
                    f"crop=476:653:0:193,scale={P.AW}:{P.AH}:flags=lanczos,fps={P.FPS}", f"{folder}/%03d.png"], check=True)
    return [Image.open(p).convert("RGB") for p in sorted(glob.glob(f"{folder}/*.png"))]

def broll(folder, nama):
    """Babak produk sahaja daripada Reels rasmi CHARMS (sudah dicrop)."""
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{P.A}/broll_{nama}.mp4", f"{folder}/%03d.png"], check=True)
    return [Image.open(p).convert("RGB") for p in sorted(glob.glob(f"{folder}/*.png"))]

def hero(t, k):
    im = debu(t)
    teks(im, "HYDRATING ESSENCE", 250, sans(38, "SemiBold"), GOLD, t / .5, spacing=12)
    teks(im, "Kulit rasa", 420, serif(132), CREAM, (t - .25) / .5)
    teks(im, "dahaga?", 575, serif(140, 500, True), GOLD, (t - .8) / .5)
    e = ease(t / 1.4)
    jar(im, 1250 + (1 - e) * 260, 300 + 40 * e + 14 * k, t, sweep=(t - 1.4) / 1.0)
    return im

def bahan(t, k):
    im = debu(t)
    jar(im, 560, 250 + 14 * k, t, sweep=(t - .5) / 1.0)
    for i, (a, b) in enumerate([("2% Nano HA", "Hyaluronic Acid"), ("Vitamin B5", "bantu kekalkan kelembapan"),
                                ("Vegan", "dan bebas ujian haiwan")]):
        p, y = (t - .15 - i * .35) / .45, 1080 + i * 220
        teks(im, a, y, serif(86), GOLD, p); teks(im, b, y + 82, sans(38), CREAM, p)
    return im

def akhir(t, k):
    im = debu(t)
    teks(im, "Titis. Tepuk. Lembap.", 290, serif(72, 500, True), GOLD, t / .5)
    jar(im, 820, 280 + 18 * k, t, sweep=(t - .7) / 1.0)
    teks(im, "Hydrating Essence", 1320, serif(94), CREAM, (t - .3) / .5)
    teks(im, "CHARMS CONCENTRATED", 1410, sans(34, "SemiBold"), CREAM, (t - .5) / .5, spacing=5)
    p = ease((t - .9) / .4)
    if p > 0:
        bw, bh = 640 * p, 124 * p
        P.ImageDraw.Draw(im).rounded_rectangle([540 - bw/2, 1540 - bh/2, 540 + bw/2, 1540 + bh/2], bh / 2, fill=GOLD)
        teks(im, "Klik bakul kuning", 1540, sans(48, "Bold"), (52, 10, 20), (t - 1.1) / .3)
    return im

with tempfile.TemporaryDirectory() as tmp:
    c = []
    for i, (start, take) in enumerate([(1.0, 2.2), (20.0, 2.8), (26.2, 2.8), (38.0, .7)]):
        os.mkdir(f"{tmp}/{i}"); c.append(klip(f"{tmp}/{i}", start, take))
    for n in ("bunga", "tuang", "kotak"):
        os.mkdir(f"{tmp}/{n}"); c.append(broll(f"{tmp}/{n}", n))
    P.render([(hero, 3.2),
              (P.babak_ciri("KENALI", "Essence", "Concentrated Hydrating Essence", c[4]), 2.4),
              (P.babak_ciri("BAHAN", "Nano HA", "2% Nano Hyaluronic Acid", c[5]), 2.4),
              (P.babak_ciri("01", "Titis", "Beberapa titis pada muka", c[1]), 2.8),
              (P.babak_ciri("02", "Tepuk", "Tepuk lembut sampai menyerap", c[2]), 2.8),
              (P.babak_ciri("SIAP", "Lembap", "Kulit rasa segar dan selesa.", c[3]), 2.0),
              (P.babak_ciri("LENGKAP", "Rutin", "Jadikan sebahagian rutin harian.", c[6]), 2.2),
              (bahan, 2.8), (akhir, 3.2)], OUT)
