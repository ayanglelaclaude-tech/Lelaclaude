"""Render 7 video hook baju Hydra Fresh daripada footage 01_FINAL_10_VIDEO."""
import subprocess, tempfile, os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC, OUT = f"{ROOT}/01_FINAL_10_VIDEO", f"{ROOT}/05_HOOK_BAJU"
FONT = "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf"
BLUE, WHITE = (20, 74, 160, 255), (255, 255, 255, 255)

# klip: (awalan fail sumber, saat mula)
K = {"muka1": ("01", .1), "muka2": ("01", 7.6), "muka3": ("02", .1), "sapu": ("02", 9.1),
     "muka4": ("04", .1), "sapu2": ("04", 4.6), "muka5": ("05", .1), "muka6": ("05", 11.0),
     "muka7": ("06", .1), "pegang": ("01", 4.6), "jar": ("05", 4.7),
     "cuci": ("07", .1), "essence": ("08", 4.6)}
CROP = {"cuci": "438:778:321:634", "pegang": "720:1280:180:640"}
ESS = {"ess_botol": 0.0, "ess_titis": 10.0, "ess_tepuk": 26.0}
CTA = "Cuba Hydra Fresh.\nKlik bakul kuning."
V = {
 "01_Baju_Dah_Cantik": [("muka1", "Baju dah cantik.\nMuka pula macam mana?"), ("pegang", "Hydra Fresh\nTinted Moisturiser"), ("sapu", "Lembap dan beri tona,\nsatu langkah."), ("muka2", CTA)],
 "02_Pilih_Baju_20_Minit": [("muka3", "Pilih baju 20 minit,\nsunscreen terus lupa?"), ("jar", "SPF50+ PA++++"), ("sapu", "Sapu dan ratakan\nsebelum keluar."), ("muka2", CTA)],
 "03_Lengan_Dah_Tutup": [("muka4", "Baju boleh tutup lengan.\nMuka, siapa nak jaga?"), ("pegang", "SPF50+ PA++++\nuntuk kegunaan harian"), ("muka5", "Iron Oxides bantu lindungi\ndaripada cahaya nampak."), ("sapu2", CTA)],
 "04_Apa_Pun_Baju": [("muka2", "Baju hitam ke putih,\nini saya pakai dulu."), ("jar", "Tona. Lembap. Lindung."), ("sapu", "Kemasan bertona\nyang kemas."), ("muka1", CTA)],
 "05_OOTD_Kulit_Kering": [("muka5", "OOTD dah siap,\ntapi kulit rasa kering?"), ("ess_botol", "Langkah 1:\nHydrating Essence"), ("ess_titis", "2% Nano Hyaluronic Acid\n+ Vitamin B5"), ("ess_tepuk", "Titis dan tepuk lembut,\nbantu kulit rasa lembap."), ("sapu2", "Langkah 2:\nHydra Fresh"), ("poster", "Combo Double Barrier"), ("muka6", "Dapatkan combonya.\nKlik bakul kuning.")],
 "06_Baju_Ada_Lapisan": [("muka7", "Baju ada lapisan.\nRutin pagi pun ada."), ("cuci", "Lapisan 1: Cuci"), ("essence", "Lapisan 2: Hidrasi"), ("sapu2", "Lapisan 3: Lindungi\nHydra Fresh SPF50+"), ("muka6", CTA)],
 "07_Tudung_Dah_Siap": [("muka6", "Tudung dah siap.\nMuka belum?"), ("pegang", "Hydra Fresh\nTinted Moisturiser"), ("sapu2", "Sapu, ratakan, siap."), ("muka4", CTA)],
}

# satu video satu warna tudung
BIRU, HIJAU = {"muka1", "muka2", "muka3", "sapu"}, {"muka4", "muka5", "muka6", "muka7", "sapu2"}
for n, b in V.items():
    assert not ({k for k, _ in b} & BIRU and {k for k, _ in b} & HIJAU), n

def kad(text, hook, path):
    im = Image.new("RGBA", (1080, 1920)); d = ImageDraw.Draw(im)
    size = 76 if hook else 64
    while True:
        f = ImageFont.truetype(FONT, size)
        if max(d.textlength(l, font=f) for l in text.split("\n")) <= 920: break
        size -= 2
    y = 250
    for line in text.split("\n"):
        w = d.textlength(line, font=f); h = int(size * 1.55)
        d.rounded_rectangle([540-w/2-30, y, 540+w/2+30, y+h], 18, fill=WHITE if hook else BLUE)
        d.text((540, y+h/2), line, font=f, fill=BLUE if hook else WHITE, anchor="mm")
        y += h + 10
    im.save(path)

def run(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)
files = {f[:2]: f"{SRC}/{f}" for f in os.listdir(SRC)}
for name, beats in V.items():
    with tempfile.TemporaryDirectory() as t:
        parts = []
        for i, (klip, text) in enumerate(beats):
            dur = 3.0 if i == 0 else 2.8
            kad(text, i == 0, f"{t}/{i}.png")
            if klip == "poster":  # poster rasmi di tengah, latar kabur
                run("-loop", "1", "-framerate", "30", "-i", f"{OUT}/aset/combo_double_barrier.jpg", "-i", f"{t}/{i}.png", "-filter_complex",
                    "[0:v]split[a][b];[a]scale=1920:1920,crop=1080:1920,boxblur=30[bg];[b]scale=1080:1080[fg];[bg][fg]overlay=0:520[v];[v][1:v]overlay,format=yuv420p",
                    "-t", str(dur), "-c:v", "libx264", "-crf", "21", f"{t}/{i}.mp4")
                parts.append(f"file '{t}/{i}.mp4'")
                continue
            if klip in ESS:  # rakaman essence: kelajuan asal, dah siap dicrop
                run("-ss", str(ESS[klip]), "-t", str(dur), "-i", f"{OUT}/aset/essence_pakai.mp4", "-i", f"{t}/{i}.png", "-filter_complex",
                    "[0:v]scale=1080:1920:flags=lanczos,fps=30[v];[v][1:v]overlay,format=yuv420p",
                    "-an", "-t", str(dur), "-c:v", "libx264", "-crf", "21", f"{t}/{i}.mp4")
                parts.append(f"file '{t}/{i}.mp4'")
                continue
            src, start = K[klip]
            # buang 30% atas (teks lama), besarkan semula ke 1080x1920; 1.3s klip diperlahankan
            take = 1.3; slow = dur / take
            run("-ss", str(start), "-t", str(take), "-i", files[src], "-i", f"{t}/{i}.png", "-filter_complex",
                f"[0:v]crop={CROP.get(klip, "756:1344:162:576")},scale=1080:1920:flags=lanczos,setpts={slow}*PTS,fps=30[v];[v][1:v]overlay,format=yuv420p",
                "-an", "-t", str(dur), "-c:v", "libx264", "-crf", "21", f"{t}/{i}.mp4")
            parts.append(f"file '{t}/{i}.mp4'")
        open(f"{t}/l.txt", "w").write("\n".join(parts))
        total = 3.0 + 2.8 * (len(beats) - 1)
        run("-f", "concat", "-safe", "0", "-i", f"{t}/l.txt", "-stream_loop", "-1", "-i", files["01"],
            "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-t", str(total),
            "-af", f"afade=t=out:st={total-.6}:d=0.6", "-movflags", "+faststart", f"{OUT}/{name}.mp4")
    print(name)
