# KasKos

KasKos adalah aplikasi Command Line Interface (CLI) untuk membantu mahasiswa dan anak kos mencatat pengeluaran sehari-hari, melihat ringkasan pengeluaran bulanan, serta mengelola budget per kategori.

## Anggota Kelompok 34

| Nama | NRP |
| --- | --- |
| Sinurat, Federico | 5025241244 |
| Hafuza Riffat | 5025251274 |

## Fitur

| ID | Fitur |
| --- | --- |
| R1 | Mencatat pengeluaran dengan tanggal otomatis, nominal, kategori, dan catatan. |
| R2 | Melihat daftar pengeluaran beserta nomor dan tanggal. |
| R3 | Menghapus pengeluaran berdasarkan nomor. |
| R4 | Melihat total pengeluaran bulan berjalan per kategori. |
| R5 | Mengatur budget bulanan per kategori dan melihat sisanya. |
| R6 | Menyimpan dan memuat pengeluaran serta budget dari file JSON. |

## Cara menjalankan

Pastikan Python 3 dan Git sudah terpasang. Aplikasi sudah dicoba di Python 3.12 dan 3.14. Clone repository, lalu masuk ke folder project:

```bash
git clone https://github.com/2627-Gasal-KPPL/kppla_group34_KasKos.git
cd kppla_group34_KasKos
python src/kaskos.py
```

Jika menggunakan `uv`, jalankan perintah berikut sebagai alternatif:

```bash
uv run python src/kaskos.py
```

Aplikasi tidak memerlukan library Python eksternal. Data disimpan secara lokal di `kaskos.json` pada direktori tempat aplikasi dijalankan. Jalankan aplikasi dari direktori yang sama untuk memuat data sebelumnya.

## Daftar perintah

| Perintah | Fungsi |
| --- | --- |
| `add <nominal> <kategori> <catatan>` | Menambahkan pengeluaran. |
| `list` | Menampilkan daftar pengeluaran. |
| `delete <nomor>` | Menghapus pengeluaran sesuai nomor pada daftar. |
| `summary` | Menampilkan ringkasan pengeluaran dan sisa budget bulan ini. |
| `budget <kategori> <nominal>` | Mengatur budget bulanan per kategori. |
| `help` | Menampilkan daftar perintah. |
| `exit` | Keluar dari aplikasi. |

Nominal ditulis sebagai bilangan bulat positif tanpa pemisah ribuan (maksimal 1000000000). Kategori terdiri dari satu kata dan tidak membedakan huruf besar-kecil (`Makan` disimpan sebagai `makan`), sedangkan catatan dapat terdiri dari beberapa kata. Nomor pada `delete` mengikuti hasil `list` terakhir, karena nomor pengeluaran bergeser setelah ada yang dihapus.

## Contoh penggunaan

Setelah aplikasi berjalan, ketik perintah berikut satu per satu:

```text
add 15000 makan nasi ayam
add 10000 transport ojek
add 20000 makan mie ayam
budget makan 100000
list
summary
```

Jika data awal kosong, total pengeluaran adalah Rp45.000, dengan pengeluaran kategori makan Rp35.000 dan sisa budget makan Rp65.000.

## Dokumentasi

- [Rencana proyek](docs/01_plan.md)
- [Requirements](docs/02_requirements.md)
- [Use case](docs/03_use_case/use_cases.md)
- [Design](docs/04_design.md)
- [Testing](docs/05_testing.md)
- [Source code](src/kaskos.py)
- [Slides presentasi](slides.pdf)

## Metode pengembangan dan pengujian

Metode SDLC yang digunakan adalah Waterfall. Pengujian fungsional dasar dilakukan dengan metode Black Box Testing. Seluruh 31 skenario pengujian pada [dokumen testing](docs/05_testing.md), yang mencakup R1–R6 serta input yang tidak valid, berstatus PASS.

## Pembagian tugas

| Anggota | Tugas |
| --- | --- |
| Federico | Plan, requirements, delete, budget, simpan dan muat data. |
| Hafuza | Use case, design, add, list, summary. |
| Bersama | Testing, review dokumentasi, dan integrasi kode. |

Final Project KPPL — Institut Teknologi Sepuluh Nopember, Semester Gasal 2026/2027.
