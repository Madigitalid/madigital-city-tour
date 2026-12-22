# City Tour 3D · Madigital.id

Skill Codex untuk merancang video perjalanan kota dari rute, foto kendaraan, landmark, dan video acuan. Contohnya memakai Bus MABOUR di Jalan Pahlawan, Madiun.

**Hasil yang bisa langsung dibuat** berupa daftar adegan, arahan kamera, dan tabel waktu per frame. Pembuatan MP4 membutuhkan aset, perangkat render 3D, dan encoder di lingkungan pengguna. Renderer khusus Madiun dan musik video asli tidak disertakan.

## Instalasi

Unduh dan ekstrak repositori. Salin folder `skills/city-tour-3d` ke `.agents/skills/` di proyek yang akan dibuka dengan Codex. Pastikan hasilnya `.agents/skills/city-tour-3d/SKILL.md`. Buka proyek di Codex. Jika belum muncul, mulai ulang Codex.

Setelah kode tersedia di GitHub, pengguna juga bisa meminta `$skill-installer` memasang skill dengan memberikan tautan GitHub ke direktori `skills/city-tour-3d`. Lihat [dokumentasi skill OpenAI](https://developers.openai.com/codex/skills/).

## Coba di Codex

> $city-tour-3d Pakai contoh MABOUR untuk menyusun shot list 48 detik di Madiun. Fokuskan kamera pada bus, Jalan Pahlawan, dan landmark. Tampilkan tabel frame dan daftar aset yang masih perlu disiapkan.

> $city-tour-3d Rancang video wisata 30 detik di kota saya. Gunakan rute dan foto yang saya lampirkan. Buat alur kamera yang halus. Pakai nama merek yang saya berikan untuk watermark dan penutup.

## Uji dari terminal

Jalankan dari folder utama repositori dengan Python 3.9 atau lebih baru. Skrip hanya menggunakan pustaka standar dan mencetak CSV.

```sh
python skills/city-tour-3d/scripts/timeline.py skills/city-tour-3d/references/mabour.json
```

Contoh berisi 11 adegan dengan total 1.152 frame pada 24 fps. Kolom akhir frame bersifat eksklusif. Untuk kota lain, salin berkas JSON, lalu ubah subjek, durasi, adegan, dan identitas merek. Durasi tiap adegan harus menghasilkan jumlah frame bulat.

## Sumber dan aset

Urutan ruas contoh mengacu pada [publikasi Dishub Kota Madiun](https://dishub.madiunkota.go.id/wisata-malam-sejuta-lampu-gratis-berikut-cara-dapat-tiket-madiun-bus-on-tour-mabour/). Periksa perubahan rute sebelum produksi. Untuk penggunaan data peta, ikuti [ketentuan OpenStreetMap](https://www.openstreetmap.org/copyright). Gunakan musik, foto, logo, dan data yang boleh dipakai dan dibagikan. Nama merek pada contoh hanya berlaku untuk contoh tersebut.
