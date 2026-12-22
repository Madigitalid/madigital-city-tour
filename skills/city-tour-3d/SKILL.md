---
name: city-tour-3d
description: Plan or produce cinematic 3D city-tour videos with mapped routes, recognizable transport, landmark shots, camera timing, and branding. Use for local transit reels or adaptations of reference videos.
---

# Produksi video tur kota 3D

Tentukan hasil yang diminta. Untuk perencanaan, berikan daftar adegan, durasi, sumber, serta aset yang dibutuhkan. Untuk permintaan video, periksa alat render dan encoder yang tersedia lalu buat dan uji MP4 bila memungkinkan. Jelaskan bagian yang belum bisa dirender jika ada kendala nyata.

1. Baca brief, durasi, rasio layar, kendaraan, kota, titik fokus, dan ejaan merek. Bedakan teks watermark dari teks penutup. Ikuti kapitalisasi masing-masing. Jangan membawa nama Madigital.id ke proyek lain tanpa permintaan.
2. Jika ada video acuan, periksa potongan adegan, arah gerak, tinggi kamera, durasi, label, dan ketukan audio. Catat waktu yang diamati. Bedakan referensi gaya dari materi yang diizinkan untuk dipublikasikan.
3. Cari sumber rute dan posisi landmark. Bedakan jalur publikasi operator, lintasan GPS, dan perkiraan visual. Periksa arah jalan, sisi bangunan terhadap kendaraan, dan titik kembali. Tandai detail yang hanya perkiraan.
4. Untuk contoh Madiun atau format brief, baca [mabour.json](references/mabour.json). Susun urutan adegan sesuai tujuan pengguna. Jalankan `python scripts/timeline.py references/mabour.json` dari folder skill untuk memeriksa contoh atau gunakan jalur ke brief pengguna. Nomor frame dimulai dari nol. Frame akhir sebuah adegan adalah frame awal adegan berikutnya.
5. Jika merender, bangun badan kendaraan, kaca, roda, dan fasad sebagai geometri 3D. Periksa siluet, proporsi, posisi poros, gril, serta keterbacaan tulisan dari depan dan samping. Putar roda menurut jarak tempuh dibagi jari-jari. Jaga kecepatan kendaraan tetap konsisten saat kamera melambat.
6. Gunakan lintasan kamera melengkung dengan percepatan halus. Uji awal, tengah, dan akhir tiap adegan untuk mendeteksi kamera menembus lampu, pohon yang menutup subjek, pantulan terlalu terang, dan tulisan terbalik. Pertahankan subjek tajam saat latar bergerak.
7. Pastikan izin penggunaan aset, khususnya audio jika video akan dibagikan. Untuk peta OpenStreetMap, tampilkan atribusi yang sesuai. Periksa durasi audio dan video, jumlah frame, perpindahan adegan, watermark dan teks penutup. Laporkan mana yang diuji dan mana yang merupakan perkiraan. Simpan revisi terpisah dari versi sebelumnya.
