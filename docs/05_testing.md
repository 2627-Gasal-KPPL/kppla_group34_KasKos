# Testing: KasKos

## Metode Pengujian

Pengujian menggunakan metode Black Box Testing,
yaitu menguji fungsi aplikasi berdasarkan input
dan output yang dihasilkan.

## Hasil Pengujian

| ID | Skenario | Expected Result | Actual Result | Status |
|----|----------|-----------------|---------------|--------|
| R1 | Menambahkan pengeluaran | Data berhasil ditambahkan | Data berhasil ditambahkan | PASS |
| R2 | Menampilkan pengeluaran | Daftar pengeluaran muncul | Daftar pengeluaran muncul | PASS |
| R3 | Menghapus pengeluaran nomor 2 | Data nomor 2 terhapus | Data berhasil dihapus | PASS |
| R4 | Menampilkan summary | Total pengeluaran Rp45.000 | Total Rp45.000 | PASS |
| R5 | Budget makan Rp100.000 | Sisa budget Rp65.000 | Sisa budget Rp65.000 | PASS |
| R6 | Menutup dan membuka aplikasi | Data sebelumnya tetap tersedia | Data berhasil dimuat kembali | PASS |

## Error Handling

| Skenario | Expected Result | Actual Result | Status |
|----------|-----------------|---------------|--------|
| delete 99 | Pengeluaran tidak ditemukan | Pengeluaran tidak ditemukan | PASS |
| Nominal bukan angka | Input ditolak | Nominal harus berupa angka | PASS |
| Nominal negatif | Input ditolak | Belum dicatat | PENDING |
| Nominal nol | Input ditolak | Belum dicatat | PENDING |
| Budget negatif | Input ditolak | Belum dicatat | PENDING |
| Perintah tidak dikenal | Pesan error muncul | Belum dicatat | PENDING |
| help | Menampilkan daftar perintah | Daftar perintah muncul | PASS |
| exit | Aplikasi berhenti | Aplikasi berhenti | PASS |

## Kesimpulan

Seluruh enam requirements utama berhasil melewati
pengujian fungsional dasar. Aplikasi dapat mencatat,
menampilkan, menghapus, menghitung pengeluaran,
mengatur budget, serta menyimpan dan memuat data.

Pengujian integrasi pada branch main perlu dilakukan
setelah penggabungan kode.
