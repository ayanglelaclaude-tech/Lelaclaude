"""Video premium Combo Double Barrier: Hydrating Essence + Hydra Fresh."""
import glob, os, subprocess, tempfile
from PIL import Image
import buat_premium as P
from buat_premium import teks, jar, debu, ease, serif, sans, GOLD, CREAM

# dua produk dalam satu gambar, rata bawah
botol = Image.open(f"{P.A}/essence.png").convert("RGBA"); pot = Image.open(f"{P.A}/jar.png").convert("RGBA")
botol = botol.resize((round(botol.width * 900 / botol.height), 900), Image.LANCZOS)
pot = pot.resize((640, round(pot.height * 640 / pot.width)), Image.LANCZOS)
combo = Image.new("RGBA", (botol.width + pot.width + 30, 900))
combo.alpha_composite(botol, (0, 0)); combo.alpha_composite(pot, (botol.width + 30, 900 - pot.height))
P.JAR = combo
OUT = f"{P.ROOT}/06_PREMIUM/Combo_Premium_01.mp4"

def klip(folder, src, start, take, crop=""):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(start), "-t", str(take), "-i", src, "-vf",
                    f"{crop}scale={P.AW}:{P.AH}:flags=lanczos,fps={P.FPS}", f"{folder}/%03d.png"], check=True)
    return [Image.open(p).convert("RGB") for p in sorted(glob.glob(f"{folder}/*.png"))]

def hero(t, k):
    im = debu(t)
    teks(im, "COMBO DOUBLE BARRIER", 250, sans(38, "SemiBold"), GOLD, t / .5, spacing=9)
    teks(im, "Dua langkah.", 420, serif(122), CREAM, (t - .25) / .5)
    teks(im, "Satu combo.", 575, serif(122, 500, True), GOLD, (t - .8) / .5)
    e = ease(t / 1.4)
    jar(im, 1200 + (1 - e) * 260, 760 + 80 * e + 30 * k, t, sweep=(t - 1.4) / 1.0)
    return im

def isi(t, k):
    im = debu(t)
    jar(im, 560, 620 + 30 * k, t, sweep=(t - .5) / 1.0)
    for i, (a, b) in enumerate([("2% Nano HA", "Hydrating Essence"), ("Vitamin E", "Hydra Fresh Tinted Moisturiser"),
                                ("SPF50+ PA++++", "perlindungan harian")]):
        p, y = (t - .15 - i * .35) / .45, 1080 + i * 220
        teks(im, a, y, serif(86), GOLD, p); teks(im, b, y + 82, sans(38), CREAM, p)
    return im

def akhir(t, k):
    im = debu(t)
    teks(im, "Lembap. Tona. Lindung.", 290, serif(70, 500, True), GOLD, t / .5)
    jar(im, 800, 900 + 40 * k, t, sweep=(t - .7) / 1.0)
    teks(im, "Double Barrier", 1300, serif(112), CREAM, (t - .3) / .5)
    teks(im, "HYDRATING ESSENCE  +  HYDRA FRESH", 1395, sans(32, "SemiBold"), CREAM, (t - .5) / .5, spacing=3)
    p = ease((t - .9) / .4)
    if p > 0:
        bw, bh = 640 * p, 124 * p
        P.ImageDraw.Draw(im).rounded_rectangle([540 - bw/2, 1530 - bh/2, 540 + bw/2, 1530 + bh/2], bh / 2, fill=GOLD)
        teks(im, "Klik bakul kuning", 1530, sans(48, "Bold"), (52, 10, 20), (t - 1.1) / .3)
    return im

ESS, HYD = f"{P.ROOT}/05_HOOK_BAJU/aset/essence_pakai.mp4", f"{P.A}/apply_hydra_v2.mp4"
with tempfile.TemporaryDirectory() as tmp:
    c = []
    for i, args in enumerate([(ESS, 20.0, 2.8, "crop=476:653:0:193,"), (ESS, 26.2, 2.8, "crop=476:653:0:193,"),
                              (HYD, 1.8, 2.8), (HYD, 4.8, 2.8), (HYD, 12.65, .8)]):
        os.mkdir(f"{tmp}/{i}"); c.append(klip(f"{tmp}/{i}", *args))
    P.render([(hero, 3.2),
              (P.babak_ciri("LANGKAH 1", "Titis", "Hydrating Essence", c[0]), 2.6),
              (P.babak_ciri("LANGKAH 1", "Tepuk", "Tepuk lembut sampai menyerap", c[1]), 2.4),
              (P.babak_ciri("LANGKAH 2", "Sapu", "Hydra Fresh Tinted Moisturiser", c[2]), 2.6),
              (P.babak_ciri("LANGKAH 2", "Ratakan", "Kemasan bertona yang kemas", c[3]), 2.4),
              (P.babak_ciri("SIAP", "Segar", "Kulit rasa lembap dan selesa.", c[4]), 2.0),
              (isi, 2.8), (akhir, 3.2)], OUT)
