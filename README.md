# project_kelompok_algo2

Aplikasi Daftar Tugas sederhana berbasis Python yang berjalan di terminal. Dibuat oleh Kelompok 2 (5 anggota, Kelas FICT-1B) dengan metode pair programming dan kolaborasi melalui GitHub.

## Fitur
1. Tambah tugas
2. Tampilkan daftar tugas (status Selesai / Belum)
3. Tandai tugas selesai
4. Hapus tugas
5. Edit tugas

Validasi yang tersedia:
- Judul tugas tidak boleh kosong atau hanya berisi spasi
- Nomor tugas harus ada dalam daftar
- Input nomor harus berupa angka (ditangkap dengan try-except ValueError)

## Cara Menjalankan
1. Pastikan Python 3 sudah terpasang.
2. Unduh atau clone repository ini.
3. Buka terminal di folder project, lalu jalankan:

```
python daftar_tugas.py
```

4. Pilih menu dengan mengetik angka 1 sampai 6.

## Contoh Tampilan
```
=== APLIKASI DAFTAR TUGAS ===
1. Tambah Tugas
2. Tampilkan Tugas
3. Tandai Selesai
4. Hapus Tugas
5. Edit Tugas
6. Keluar
Pilih:
```

## Anggota dan Pembagian Tugas
| Anggota | Peran | Bagian yang dikerjakan |
|---|---|---|
| Dhea Anita | Driver | Tambah tugas dan tampilkan tugas |
| Nadia Aprilia | Navigator | Validasi judul dan tandai selesai |
| Mini Natalogi | Pembuat repository | Membuat akun dan repository GitHub, hapus tugas, dan edit tugas |
| Nurlita | Tester | Menguji semua fitur dan memberi feedback |
| M. Ramdan Januario | GitHub Manager | Branch, review pull request, merge ke main, dan laporan |

## Alur Kolaborasi
1. Repository dibuat dan anggota diundang sebagai collaborator
2. Setiap anggota membuat branch sendiri
3. Perubahan di-commit lalu diajukan lewat pull request
4. Pull request direview dan diberi feedback
5. Setelah disetujui, di-merge ke branch main
6. Hasil gabungan diuji oleh tester
