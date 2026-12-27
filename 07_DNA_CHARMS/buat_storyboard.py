"""Lakaran storyboard Hydra Fresh (tema DNA CHARMS). Guna: python3 buat_storyboard.py <folder bingkai>"""
import sys, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = sys.argv[1]
ROOT = __file__.rsplit("/", 2)[0]
CREAM, GOLD, DARK, INK = (250, 245, 238), (166, 124, 46), (110, 79, 20), (43, 35, 32)
def serif(s):
    f = ImageFont.truetype(f"{ROOT}/06_PREMIUM/aset/Playfair.ttf", s); f.set_variation_by_name("Bold"); return f
def sans(s, w="SemiBold"):
    return ImageFont.truetype(f"/usr/share/fonts/opentype/inter/Inter-{w}.otf", s)

def cover(n, top=0, bottom=1):
    im = Image.open(f"{S}/{n}.png").convert("RGB")
    im = im.crop((0, int(im.height * top), im.width, int(im.height * bottom)))
    k = max(1080 / im.width, 1920 / im.height)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    x, y = (im.width - 1080) // 2, (im.height - 1920) // 2
    return im.crop((x, y, x + 1080, y + 1920))

# Zon selamat: x 70-940, y 260-1440 (kiri sedikit kerana butang di kanan)
CX = 505
def text(im, t, y, font, fill=(255, 255, 255), shadow=True):
    if shadow:
        sh = Image.new("RGBA", im.size); ImageDraw.Draw(sh).text((CX, y + 3), t, font=font, fill=(0, 0, 0, 210), anchor="mm")
        sh = sh.filter(ImageFilter.GaussianBlur(8)); im.paste(sh, (0, 0), sh); im.paste(sh, (0, 0), sh)
    d = ImageDraw.Draw(im); d.text((CX, y), t, font=font, fill=fill, anchor="mm")
    box = d.textbbox((CX, y), t, font=font, anchor="mm")
    assert box[0] >= 70 and box[2] <= 940 and box[1] >= 260 and box[3] <= 1440, (t, box)
def pill(im, t, y, size=40, fill=GOLD, ink=(255, 255, 255)):
    f = sans(size, "Bold"); w = f.getlength(t) + 80
    ImageDraw.Draw(im).rounded_rectangle([CX - w/2, y - size, CX + w/2, y + size], size, fill=fill)
    text(im, t, y, f, ink, False)

def kulit():
    """Ilustrasi asal: sinar matahari ke atas lapisan kulit."""
    im = Image.new("RGB", (1080, 1920), CREAM); d = ImageDraw.Draw(im)
    d.ellipse([90, 560, 290, 760], fill=(244, 184, 60))
    for i in range(5):
        x = 240 + i * 150
        d.line([(x - 90, 700), (x + 60, 1000)], fill=(232, 160, 50), width=12)
        d.polygon([(x + 78, 1036), (x + 34, 996), (x + 80, 978)], fill=(232, 160, 50))
    for y0, c in [(1040, (240, 190, 165)), (1130, (232, 160, 145)), (1300, (205, 115, 120))]:
        d.polygon([(70, 1420)] + [(x, y0 + 14 * math.sin(x / 45)) for x in range(70, 941, 10)] + [(940, 1420)], fill=c)
    random.seed(4)
    for _ in range(55):
        x, y = random.randint(95, 915), random.randint(1170, 1390)
        d.ellipse([x - 13, y - 9, x + 13, y + 9], fill=(245, 205, 190))
    return im

frames = []
a = cover("s1"); pill(a, "CHARMS Hydra Fresh", 310); text(a, "Selalu kena", 430, serif(90)); text(a, "panas matahari?", 540, serif(90)); frames.append(a)
a = kulit(); text(a, "Sinar UV boleh", 340, serif(78), INK, False); text(a, "menjejaskan kulit.", 440, serif(78), INK, False); text(a, "Ilustrasi", 1400, sans(34, "Bold"), INK, False); frames.append(a)
a = cover("s3", .345, 1); pill(a, "Satu langkah pagi", 320); text(a, "Pelembap berwarna", 440, serif(80)); text(a, "SPF50+ PA++++", 1350, serif(88)); frames.append(a)
a = cover("s4", .345, 1); pill(a, "Bahan: Iron Oxides", 320); text(a, "Bantu lindungi kulit", 440, serif(74)); text(a, "daripada cahaya nampak.", 535, serif(70)); frames.append(a)
a = cover("s5"); pill(a, "Hydra Fresh", 320); text(a, "Warna sekata,", 440, serif(82)); text(a, "rasa lembap.", 540, serif(82)); frames.append(a)
# babak kepercayaan: ikon halal + dermatologi daripada video final terdahulu
a = Image.new("RGB", (1080, 1920), CREAM); src = Image.open(f"{S}/s6.png").convert("RGB")
w, h = src.size; ic = src.crop((int(w * .24), int(h * .23), int(w * .76), int(h * .74)))
ic = ic.resize((540, round(ic.height * 540 / ic.width)), Image.LANCZOS); a.paste(ic, (CX - 270, 560))
text(a, "Halal dan diuji", 340, serif(78), INK, False); text(a, "secara dermatologi.", 440, serif(78), DARK, False); frames.append(a)
a = cover("s7", .345, 1); a = Image.blend(a, Image.new("RGB", a.size, (60, 40, 10)), .18)
pill(a, "CHARMS Hydra Fresh", 320); text(a, "Lindungi kulit", 440, serif(90)); text(a, "mulai pagi ini.", 550, serif(90)); pill(a, "Klik bakul kuning", 1350, 56); frames.append(a)

INFO = [("1", "0.0-2.5 s", "Hook", "Anda pegang Hydra Fresh (klip 13 Dis)", "Whoosh"),
        ("2", "2.5-5.0 s", "Masalah", "Ilustrasi matahari dan lapisan kulit", "Bunyi sinar"),
        ("3", "5.0-8.0 s", "Penyelesaian", "Tekstur krim dalam jar", "Pop"),
        ("4", "8.0-11.0 s", "Bukti bahan", "Jar dipusing dalam tangan", "Ding"),
        ("5", "11.0-13.5 s", "Jangkaan", "Anda bercakap dan tunjuk pipi (13 Dis)", "Swipe"),
        ("6", "13.5-16.0 s", "Kepercayaan", "Ikon halal dan dermatologi", "Ding lembut"),
        ("7", "16.0-19.0 s", "Tindakan (CTA)", "Jar dengan butang beli", "Klik + chime")]
W, H = 432, 768
sheet = Image.new("RGB", (4 * 470 + 30, 2 * 920 + 190), CREAM); d = ImageDraw.Draw(sheet)
d.rectangle([0, 0, sheet.width, 140], fill=DARK)
d.text((40, 70), "Storyboard: Hydra Fresh · \"Selalu kena panas?\" · 19 saat · 9:16", font=serif(50), fill=(255, 255, 255), anchor="lm")
for i, (fr, (no, masa, peranan, visual, sfx)) in enumerate(zip(frames, INFO)):
    z = Image.new("RGBA", fr.size); zd = ImageDraw.Draw(z)
    for r in ([0, 0, 1080, 260], [0, 1440, 1080, 1920], [0, 260, 70, 1440], [940, 260, 1080, 1440]):
        zd.rectangle(r, fill=(220, 30, 30, 50))
    fr = Image.alpha_composite(fr.convert("RGBA"), z).convert("RGB")
    x, y = 30 + (i % 4) * 470, 170 + (i // 4) * 920
    sheet.paste(fr.resize((W, H), Image.LANCZOS), (x, y))
    d.text((x, y + 795), f"{no}. {peranan}  ({masa})", font=sans(27, "Bold"), fill=DARK, anchor="lm")
    d.text((x, y + 835), visual, font=sans(21, "Regular"), fill=INK, anchor="lm")
    d.text((x, y + 868), f"Bunyi: {sfx}", font=sans(21, "Regular"), fill=GOLD, anchor="lm")
x, y = 30 + 3 * 470, 170 + 920
d.rounded_rectangle([x, y, x + W, y + H], 24, fill=(255, 255, 255))
for j, t in enumerate(["Nota", "", "Merah = luar zon selamat,", "tiada teks di situ.", "", "Sasaran: wanita 30-55 tahun.", "Matlamat: klik bakul kuning.", "", "Tawaran \"Beli 2 Percuma 1\"", "hanya dimasukkan jika", "promo itu masih berjalan.", "", "Muzik: pilih daripada", "pustaka komersial TikTok."]):
    d.text((x + 30, y + 50 + j * 46), t, font=sans(27, "Bold" if j == 0 else "Regular"), fill=INK, anchor="lm")
sheet.save(f"{ROOT}/07_DNA_CHARMS/storyboard_hydra_panas.jpg", quality=90)
