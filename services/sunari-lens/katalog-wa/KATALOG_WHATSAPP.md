# 📷 Katalog WhatsApp Business: Sunari Lens

10 slide persegi **1080×1080** (format gambar katalog WhatsApp), gaya poster Sunari Lens.

- `png/`: kualitas penuh (lossless)
- `jpg/`: kualitas tinggi, lebih ringan untuk diunggah
- `Sunari_Lens_Katalog_WhatsApp.pdf`: semua slide dalam 1 file (untuk dikirim sebagai dokumen)
- `DESKRIPSI_SLIDE.txt`: deskripsi siap salin untuk tiap slide (01–10)
- `Sunari_Lens_Katalog_WhatsApp_PNG.zip`: 10 PNG + teks item katalog + deskripsi 10 slide (.txt) dalam 1 file ZIP (dibuat oleh `render.js`, tidak disimpan di git)

Buat ulang: `python3 services/sunari-lens/katalog-wa/build_katalog.py && node services/sunari-lens/katalog-wa/render.js`

## Urutan slide

| # | File | Isi |
|---|---|---|
| 01 | `01-sampul` | Sampul: "Abadikan Momenmu di Bawah Senja", mulai Rp150.000 |
| 02 | `02-pilihan-paket` | 3 paket berdampingan + inklusi singkat |
| 03 | `03-foto-senja` | Foto Senja · Rp150.000 · 17.00–18.30 · cocok untuk · spot · tips 4 fase cahaya |
| 04 | `04-halfday-lens` | Sunari Halfday Lens ★ · Rp500.000 · cocok untuk · spot |
| 05 | `05-fullday-lens` | Sunari Fullday Lens · Rp900.000 · contoh alur pagi → senja |
| 06 | `06-yang-anda-dapatkan` | Inklusi semua paket + fungsi 4 lensa (35, 50, 70–300, 18–105mm) |
| 07 | `07-lokasi-foto` | 8 spot foto + jam terbaik tiap spot (dari Panduan Senja) |
| 08 | `08-jam-terbaik` | 4 fase cahaya senja + tips persiapan sesi |
| 09 | `09-inspirasi-foto` | 6 foto suasana asli di SunaRi |
| 10 | `10-cara-booking` | 4 langkah booking + kontak & alamat |

## Cara unggah
*WhatsApp Business → Alat bisnis → Katalog → Tambah item baru.* Satu item bisa memuat **hingga 10 foto**.

Saran: buat **4 item**, yaitu 1 item katalog lengkap + 3 item per paket (supaya pelanggan bisa langsung memilih paket & bertanya harga).

---

### Item 1: Katalog lengkap
- **Nama:** Sunari Lens: Jasa Foto & Video
- **Harga:** *(kosongkan)*
- **Foto:** slide 01 → 10 (urut)
- **Tautan:** https://wa.me/6282189033044
- **Kode item:** LENS-00
- **Deskripsi:**
```
📷 Sunari Lens: jasa foto & video profesional di SunaRi Beach Resort Selayar.

Pilihan paket:
• Foto Senja (17.00–18.30, ±1,5 jam): Rp150.000
• Sunari Halfday Lens (setengah hari): Rp500.000 ⭐ paling diminati
• Sunari Fullday Lens (seharian penuh): Rp900.000

Semua paket termasuk 1 fotografer profesional, kamera DSLR dengan 4 lensa (35mm, 50mm, tele 70–300mm, 18–105mm), file foto & video mentah, serta editing foto + video.

📍 8 spot foto: bibir pantai, ayunan raksasa, teras VIP Standard, di atas kayak, pohon tepi pantai, payung & lampu gantung, taman & gazebo, Bajoy Beach Resto.

DP 50% untuk mengunci tanggal · pelunasan H-1 · hasil maks. 7 hari kerja.
Semua sesi hanya di SunaRi Beach Resort Selayar.

Chat kami untuk cek tanggal 🌅
```

### Item 2: Foto Senja
- **Nama:** Sunari Lens: Foto Senja
- **Harga:** Rp150.000
- **Foto:** slide 03, 06, 07, 08, 10
- **Kode item:** LENS-01
- **Deskripsi:**
```
🌅 Sesi foto senja 17.00–18.30 WITA (±1,5 jam) di Pantai Sunari.

Sesi ini mencakup 4 fase cahaya: golden hour, sunset, afterglow & blue hour.

Cocok untuk: lamaran, honeymoon & anniversary, portrait siluet senja.
Spot disarankan: bibir pantai, ayunan raksasa, payung & lampu gantung.

Termasuk: 1 fotografer profesional · DSLR 4 lensa · file mentah · editing foto + video.
DP 50% · pelunasan H-1 · hasil maks. 7 hari kerja.
```

### Item 3: Sunari Halfday Lens
- **Nama:** Sunari Lens: Halfday ⭐
- **Harga:** Rp500.000
- **Foto:** slide 04, 06, 07, 09, 10
- **Kode item:** LENS-02
- **Deskripsi:**
```
⭐ Paket paling diminati: sesi foto setengah hari di SunaRi Beach Resort.

Cocok untuk: prewedding, foto wisuda, ulang tahun & keluarga, katalog produk UMKM.
Spot disarankan: taman & gazebo, teras VIP Standard, bibir pantai, ayunan raksasa.
Tips: pilih sesi sore agar foto ditutup dengan senja.

Termasuk: 1 fotografer profesional · DSLR 4 lensa · file mentah · editing foto + video.
DP 50% · pelunasan H-1 · hasil maks. 7 hari kerja.
```

### Item 4: Sunari Fullday Lens
- **Nama:** Sunari Lens: Fullday
- **Harga:** Rp900.000
- **Foto:** slide 05, 06, 07, 09, 10
- **Kode item:** LENS-03
- **Deskripsi:**
```
☀️🌅 Sesi foto & video seharian penuh di SunaRi Beach Resort.

Cocok untuk: liburan keluarga, reuni & rombongan, konten brand + video.
Contoh alur: pagi di taman → siang di pantai → sore di ayunan → senja di bibir pantai.

Termasuk: 1 fotografer profesional · DSLR 4 lensa · file mentah · editing foto + video.
DP 50% · pelunasan H-1 · hasil maks. 7 hari kerja.
```

---

## Catatan sumber data
- Harga, inklusi & ketentuan: `services/PAKET_FOTO_SUNARI_LENS.md`
- Jam fase cahaya, jam terbaik tiap spot & harga sewa kayak: Panduan Senja (`social/SUNSET_GUIDE.md`, `social/build_sunset.py`)
- Foto: `assets/photos/` (lihat `KATALOG_FOTO.md`); slide 09 ditandai sebagai *inspirasi suasana*, bukan portofolio hasil Sunari Lens.

## Perlu dicek sebelum unggah
- [ ] Jam sesi Halfday & Fullday (belum ada jam pasti, jadi di slide hanya tertulis "setengah hari" / "seharian penuh")
- [ ] Apakah sesi foto boleh di Teras VIP Standard untuk tamu yang tidak menginap di kamar itu
- [ ] Apakah sesi foto boleh di Bajoy Beach Resto saat jam makan malam
