# Testing: KasKos

## Metode Pengujian

Pengujian menggunakan metode Black Box Testing,
yaitu menguji fungsi aplikasi berdasarkan input
dan output yang dihasilkan.

## Hasil Pengujian

| ID | Req | Input | Diharapkan | Hasil Asli | Status |
|----|-----|-------|------------|------------|--------|
| T1 | R1 | `add 15000 makan Nasi padang` | Pengeluaran tercatat | Pengeluaran ditambahkan: Rp15.000 | PASS |
| T2 | R1 | `add 20000 Makan Ayam geprek` | Kategori disimpan dalam huruf kecil | Pengeluaran ditambahkan: Rp20.000, di `list` tampil sebagai `makan` | PASS |
| T3 | R1 | `add abc makan Nasi` | Ditolak, nominal bukan angka | Nominal harus berupa angka | PASS |
| T4 | R1 | `add -5000 makan Nasi` | Ditolak, nominal negatif | Nominal harus lebih dari 0 | PASS |
| T5 | R1 | `add 0 makan Nasi` | Ditolak, nominal nol | Nominal harus lebih dari 0 | PASS |
| T6 | R1 | `add 99999999999 makan Nasi` | Ditolak, melebihi batas | Nominal maksimal Rp1.000.000.000 | PASS |
| T7 | R1 | `add 5000 transport` | Ditolak, catatan tidak diisi | Format: add <nominal> <kategori> <catatan> | PASS |
| T8 | R1 | `add` | Ditolak, argumen kosong | Format: add <nominal> <kategori> <catatan> | PASS |
| T9 | R2 | `list` saat belum ada data | Pesan data kosong | Belum ada pengeluaran | PASS |
| T10 | R2 | `list` setelah 4 pengeluaran dicatat | Semua pengeluaran tampil dengan nomor, tanggal, kategori, nominal, catatan | 4 baris, contoh: `1. 2026-12-14 \| makan \| Rp15.000 \| Nasi padang` | PASS |
| T11 | R3 | `delete 4` | Pengeluaran nomor 4 terhapus | Pengeluaran 4 dihapus, `list` tinggal 3 baris | PASS |
| T12 | R3 | `delete 99` | Ditolak, nomor tidak ada | Pengeluaran tidak ditemukan | PASS |
| T13 | R3 | `delete abc` | Ditolak, nomor bukan angka | Nomor harus berupa angka | PASS |
| T14 | R3 | `delete` | Ditolak, nomor kosong | Nomor harus berupa angka | PASS |
| T15 | R4 | `summary` saat belum ada data | Total Rp0, aplikasi tidak crash | Ringkasan bulan 12-2026: Total pengeluaran: Rp0 | PASS |
| T16 | R4 | `summary` dengan makan Rp35.000 dan transport Rp10.000 | Total per kategori dan total semua | makan: Rp35.000, transport: Rp10.000, Total pengeluaran: Rp45.000 | PASS |
| T17 | R4 | Ada pengeluaran tanggal 30-11-2026, lalu `summary` di bulan Desember | Pengeluaran bulan lalu tidak dihitung | Total pengeluaran: Rp0 | PASS |
| T18 | R5 | `budget makan 100000` | Budget makan tersimpan | Budget makan diatur: Rp100.000 | PASS |
| T19 | R5 | `summary` setelah T18 | Sisa budget makan Rp65.000 | Budget: Rp100.000, Sisa budget: Rp65.000 | PASS |
| T20 | R5 | `budget transport 5000`, lalu `summary` | Muncul peringatan budget terlampaui | Sisa budget: Rp-5.000, Peringatan: Budget terlampaui! | PASS |
| T21 | R5 | `budget makan -1000` | Ditolak, nominal negatif | Nominal harus lebih dari 0 | PASS |
| T22 | R5 | `budget makan 0` | Ditolak, nominal nol | Nominal harus lebih dari 0 | PASS |
| T23 | R5 | `budget makan` | Ditolak, nominal kosong | Format: budget <kategori> <nominal> | PASS |
| T24 | R5 | `budget makan abc` | Ditolak, nominal bukan angka | Nominal harus berupa angka | PASS |
| T25 | R6 | `exit`, buka aplikasi lagi, lalu `list` | Data sebelumnya masih ada | 3 pengeluaran yang sama tampil, budget makan dan transport ada di `kaskos.json` | PASS |
| T26 | R6 | Isi `kaskos.json` dirusak (`{rusak`), lalu aplikasi dibuka | File lama dicadangkan, aplikasi mulai dengan data kosong | File data rusak, disimpan sebagai kaskos.json.bak. Mulai dengan data kosong | PASS |
| T27 | - | `foo` | Pesan perintah tidak dikenal | Perintah tidak dikenal. Ketik help untuk melihat daftar perintah | PASS |
| T28 | - | Baris kosong (langsung Enter) | Diabaikan, prompt muncul lagi | Tidak ada pesan, prompt `>` muncul lagi | PASS |
| T29 | - | `help` | Daftar perintah tampil | Daftar 7 perintah tampil | PASS |
| T30 | - | `exit` | Aplikasi berhenti | Sampai jumpa! | PASS |
| T31 | - | Input habis (EOF) | Aplikasi berhenti tanpa error | Sampai jumpa!, exit code 0 | PASS |

## Temuan

- Catatan pada `add` wajib diisi (T7). R1 memang menyebut catatan sebagai bagian dari pengeluaran, jadi perilaku ini kami anggap sesuai.
- Saat budget terlampaui, sisa budget tampil sebagai angka minus, misalnya `Rp-5.000` (T20). Hitungannya benar dan peringatannya muncul, hanya tampilannya kurang rapi.

## Kesimpulan

Total ada 31 test case dan semuanya PASS pada run pertama. Setiap requirement R1 sampai R6 punya minimal satu test, ditambah test untuk input salah dan perintah umum. Karena tidak ada yang gagal, run kedua tidak diperlukan. Aplikasi juga tidak pernah crash selama pengujian.
