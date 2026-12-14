# KasKos

Aplikasi CLI untuk mencatat pengeluaran anak kos. Pengguna bisa mencatat pengeluaran per kategori, mengatur budget bulanan tiap kategori, dan melihat sisa budget bulan ini.

## Anggota

Kelompok 34

* Sinurat, Federico (NRP: 5025241244)
* Hafuza Riffat (NRP: 5025251274)

## Cara Menjalankan

Butuh Python 3, tanpa library tambahan. Sudah dicoba di Python 3.12 dan 3.14.

```bash
python src/kaskos.py
```

Data disimpan di `kaskos.json` di folder tempat perintah dijalankan, lalu dimuat lagi saat aplikasi dibuka.

## Perintah

| Perintah | Kegunaan |
|----------|----------|
| `add <nominal> <kategori> <catatan>` | Mencatat pengeluaran |
| `list` | Menampilkan semua pengeluaran |
| `delete <nomor>` | Menghapus pengeluaran |
| `summary` | Ringkasan pengeluaran bulan ini per kategori dan sisa budget |
| `budget <kategori> <nominal>` | Mengatur budget bulanan untuk satu kategori |
| `help` | Menampilkan daftar perintah |
| `exit` | Keluar dari aplikasi |

Nominal ditulis sebagai angka bulat tanpa titik, misalnya `15000`.

## Contoh

```text
> add 15000 makan Nasi padang
Pengeluaran ditambahkan: Rp15.000
> add 10000 transport Ojol
Pengeluaran ditambahkan: Rp10.000
> budget makan 600000
Budget makan diatur: Rp600.000
> list
Daftar pengeluaran:
1. 2026-12-14 | makan | Rp15.000 | Nasi padang
2. 2026-12-14 | transport | Rp10.000 | Ojol
> summary
Ringkasan bulan 12-2026:
makan: Rp15.000
  Budget: Rp600.000
  Sisa budget: Rp585.000
transport: Rp10.000
Total pengeluaran: Rp25.000
> delete 2
Pengeluaran 2 dihapus
> exit
Sampai jumpa!
```

## Dokumen

* [Plan](docs/01_plan.md)
* [Requirements](docs/02_requirements.md)
* [Use Case](docs/03_use_case/use_case.md)
* [Design](docs/04_design.md)
* [Testing](docs/05_testing.md)
