---
name: charms-edit
description: Edit video Charms daripada footage mentah kepada preview, storyboard dan caption. Guna bila founder minta edit video Charms.
---
Baca `CLAUDE.md`, `brand-dna/brand.md` dan fail produk berkaitan dahulu.

1. Minta atau semak folder footage. Salin ke `projects/<tarikh-nama>/source/`; jangan sentuh yang asal.
2. Kenal pasti produk, objektif (awareness/consideration/conversion) dan templat.
3. Audit footage: `ffprobe` setiap klip, contact sheet bingkai, nota klip goyang/gelap/berulang.
4. Transkripsi (Whisper, lokal) dengan masa per perkataan. Untuk memotong sahaja; TIADA subtitle pada video.
5. Pilih hook terkuat. Senaraikan potongan "urm/aaa" dan ulangan; jangan potong ayat.
6. Storyboard bertanda masa + teks overlay.
7. Cadang teks, visual, sijil (jika disebut) dan caption TikTok/Reels dengan kata kunci carian.
   BERHENTI: minta kelulusan storyboard.
8. Bina dengan HyperFrames + GSAP.
9. QC: 1080x1920, 30 fps, H.264/AAC, durasi, safe zone, loudness, tiada muzik/subtitle, ayat penuh, dakwaan berstatus BOLEH.
10. Hasilkan preview di `projects/<nama>/preview/`.
    BERHENTI: tunggu kelulusan jelas.
11. Selepas lulus sahaja, render akhir ke `exports/`.

Kemas kini `projects/<nama>/status.json` pada setiap peringkat.
Untuk batch: setiap video mesti berbeza hook, angle dan susunan klip.
