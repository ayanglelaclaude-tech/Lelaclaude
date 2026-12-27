"""Draf video premium Advance Night Spa (gambar produk sahaja, tema malam)."""
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import buat_premium as P
from buat_premium import teks, garis, jar, debu, ease, serif, sans, GOLD, CREAM

P.JAR = Image.open(f"{P.A}/nightspa.png").convert("RGBA")
OUT = f"{P.ROOT}/06_PREMIUM/NightSpa_Premium_01.mp4"

# latar biru malam dengan bulan sabit
bg = Image.new("RGB", (1080, 1920), (7, 11, 30))
glow = Image.new("L", bg.size, 0); ImageDraw.Draw(glow).ellipse([-150, 520, 1230, 1600], fill=255)
bg = Image.composite(Image.new("RGB", bg.size, (38, 52, 108)), bg, glow.filter(ImageFilter.GaussianBlur(230)))
moon = Image.new("L", bg.size, 0); d = ImageDraw.Draw(moon)
d.ellipse([850, 80, 970, 200], fill=255); d.ellipse([815, 60, 935, 180], fill=0)
bg.paste(Image.new("RGB", bg.size, GOLD), (0, 0), moon.filter(ImageFilter.GaussianBlur(1)))
P.BG = bg

def hero(t, k):
    im = debu(t)
    teks(im, "ADVANCE NIGHT SPA", 270, sans(38, "SemiBold"), GOLD, t / .5, spacing=11)
    teks(im, "Malam ni,", 430, serif(128), CREAM, (t - .25) / .5)
    teks(im, "kulit pun rehat.", 585, serif(112, 500, True), GOLD, (t - .8) / .5)
    e = ease(t / 1.4)
    jar(im, 1200 + (1 - e) * 260, 760 + 90 * e + 30 * k, t, sweep=(t - 1.4) / 1.0)
    return im

def senarai(tajuk, isi):
    def f(t, k):
        im = debu(t)
        teks(im, tajuk, 270, sans(36, "SemiBold"), GOLD, t / .4, spacing=9)
        jar(im, 650, 600 + 40 * k, t, sweep=(t - .6) / 1.0)
        for i, (a, b) in enumerate(isi):
            p, y = (t - .2 - i * .45) / .45, 1120 + i * 230
            teks(im, a, y, serif(84), CREAM, p); teks(im, b, y + 84, sans(38), GOLD, p)
            if i < len(isi) - 1: garis(im, y + 140, (t - .4 - i * .45) / .5, 200)
        return im
    return f

def akhir(t, k):
    im = debu(t)
    teks(im, "Rehat malam, segar esok.", 310, serif(64, 500, True), GOLD, t / .5)
    jar(im, 820, 800 + 40 * k, t, sweep=(t - .7) / 1.0)
    teks(im, "Advance Night Spa", 1300, serif(100), CREAM, (t - .3) / .5)
    teks(im, "CHARMS  ·  RAISE YOUR LIFE", 1395, sans(32, "SemiBold"), CREAM, (t - .5) / .5, spacing=4)
    p = ease((t - .9) / .4)
    if p > 0:
        bw, bh = 640 * p, 124 * p
        ImageDraw.Draw(im).rounded_rectangle([540 - bw/2, 1530 - bh/2, 540 + bw/2, 1530 + bh/2], bh / 2, fill=GOLD)
        teks(im, "Klik bakul kuning", 1530, sans(48, "Bold"), (10, 16, 42), (t - 1.1) / .3)
    return im

P.render([(hero, 3.4),
          (senarai("SEMASA ANDA TIDUR", [("Lembap", "bantu pulihkan kelembapan"), ("Segar", "untuk kulit nampak letih"),
                                         ("Licin", "kulit terasa lebih halus")]), 4.2),
          (senarai("RUTIN MALAM", [("Cuci", "bersihkan muka"), ("Essence", "titis dan tepuk"),
                                   ("Night Spa", "sapu sebelum tidur")]), 4.0),
          (akhir, 3.4)], OUT)
