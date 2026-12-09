# LogiRoute Engine — SmartLogistics Hub

Proyek akhir Algoritma dan Pemrograman: simulasi pengelolaan inventaris dan navigasi gudang menggunakan Python.

## Fitur utama
- Memuat dataset inventaris resmi dari CSV.
- Registrasi paket baru dengan validasi kondisi dan atribut.
- Penentuan zona/rak berdasarkan kategori dan ketersediaan.
- Custom Hash Table untuk pengindeksan berdasarkan Tracking ID.
- Sorting dan Searching.
- Navigasi gudang menggunakan Graph (BFS dan DFS).
- Benchmark runtime dan analisis kompleksitas Big-O.

## Dataset
Gunakan CSV resmi dari dosen tanpa mengubah isi data. Seluruh baris dataset awal harus dimuat, termasuk paket berkondisi Rusak yang memiliki lokasi RETUR. Paket Rusak yang baru masuk melalui Intake tetap ditolak.
## Struktur proyek
Implementasi dibagi ke dalam modul pada direktori `modules/`. Detail penggunaan dan cara menjalankan program akan ditambahkan seiring pengembangan.

## Dataset
Gunakan file CSV resmi dari dosen tanpa mengubah isi data. Seluruh baris dataset awal harus dimuat, termasuk paket berkondisi Rusak yang memiliki lokasi RETUR. Paket Rusak yang baru masuk melalui proses Intake tetap ditolak.

## Kolaborasi
- `main`: versi stabil.
- `dev`: integrasi fitur.
- `feature/*`: pekerjaan per modul.

Semua perubahan fitur diajukan melalui Pull Request ke `dev`.
