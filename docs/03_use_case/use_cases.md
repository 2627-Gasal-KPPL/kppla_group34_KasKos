# Use Case: KasKos

## Aktor
Mahasiswa atau anak kos yang ingin mengelola pengeluaran sehari-hari.

## Daftar Use Case

| ID | Use Case | Deskripsi | Requirement |
|----|----------|-----------|-------------|
| UC01 | Add Expense | Mencatat pengeluaran baru | R1 |
| UC02 | List Expenses | Melihat daftar pengeluaran | R2 |
| UC03 | Delete Expense | Menghapus pengeluaran | R3 |
| UC04 | View Summary | Melihat ringkasan pengeluaran bulanan | R4 |
| UC05 | Set Budget | Mengatur budget per kategori | R5 |
| UC06 | View Remaining Budget | Melihat sisa budget melalui summary | R5 |

## Penyimpanan Data
Sistem menyimpan pengeluaran dan budget secara otomatis
ke dalam file kaskos.json dan memuatnya kembali ketika
aplikasi dijalankan (R6).

## Use Case Diagram

```mermaid
flowchart LR
    U[Mahasiswa / Anak Kos]

    subgraph KasKos
        A([Add Expense])
        B([List Expenses])
        C([Delete Expense])
        D([View Summary])
        E([Set Budget])
        F([View Remaining Budget])
    end

    U --- A
    U --- B
    U --- C
    U --- D
    U --- E
    D -.-> F
```

Versi gambar dari diagram di atas:

![Use case diagram](use_case_diagram.png)

## Deskripsi Use Case

### UC01: Add Expense
- **Aktor:** Mahasiswa / anak kos
- **Requirement:** R1, R6
- **Langkah utama:**
  1. Pengguna mengetik `add <nominal> <kategori> <catatan>`, contoh `add 15000 makan Nasi padang`.
  2. Sistem memeriksa nominal.
  3. Sistem menyimpan pengeluaran dengan tanggal hari ini. Kategori disimpan dalam huruf kecil.
  4. Sistem menyimpan data ke `kaskos.json`.
  5. Sistem menampilkan `Pengeluaran ditambahkan: Rp15.000`.
- **Input salah:**
  - Argumen kurang, termasuk catatan kosong → `Format: add <nominal> <kategori> <catatan>`
  - Nominal bukan angka → `Nominal harus berupa angka`
  - Nominal nol atau negatif → `Nominal harus lebih dari 0`
  - Nominal di atas 1.000.000.000 → `Nominal maksimal Rp1.000.000.000`

### UC02: List Expenses
- **Aktor:** Mahasiswa / anak kos
- **Requirement:** R2
- **Langkah utama:**
  1. Pengguna mengetik `list`.
  2. Sistem menampilkan `Daftar pengeluaran:` lalu setiap pengeluaran dengan format
     `nomor. tanggal | kategori | nominal | catatan`.
- **Input salah:**
  - Belum ada data → `Belum ada pengeluaran`
  - Ada argumen tambahan → `Format: list`

### UC03: Delete Expense
- **Aktor:** Mahasiswa / anak kos
- **Requirement:** R3, R6
- **Langkah utama:**
  1. Pengguna mengetik `delete <nomor>` sesuai nomor di `list`, contoh `delete 2`.
  2. Sistem mencari pengeluaran dengan nomor tersebut.
  3. Sistem menghapus pengeluaran dan menyimpan data ke `kaskos.json`.
  4. Sistem menampilkan `Pengeluaran 2 dihapus`.
- **Input salah:**
  - Nomor kosong atau bukan angka → `Nomor harus berupa angka`
  - Nomor tidak ada di daftar → `Pengeluaran tidak ditemukan`

### UC04: View Summary
- **Aktor:** Mahasiswa / anak kos
- **Requirement:** R4
- **Langkah utama:**
  1. Pengguna mengetik `summary`.
  2. Sistem mengambil pengeluaran bulan berjalan saja.
  3. Sistem menampilkan `Ringkasan bulan <bulan>-<tahun>:`, total per kategori,
     dan `Total pengeluaran`.
- **Input salah:**
  - Ada argumen tambahan → `Format: summary`
- **Kondisi lain:**
  - Belum ada pengeluaran bulan ini → tetap tampil dengan `Total pengeluaran: Rp0`

### UC05: Set Budget
- **Aktor:** Mahasiswa / anak kos
- **Requirement:** R5, R6
- **Langkah utama:**
  1. Pengguna mengetik `budget <kategori> <nominal>`, contoh `budget makan 100000`.
  2. Sistem memeriksa nominal.
  3. Sistem menyimpan budget kategori tersebut ke `kaskos.json`.
     Kalau kategori sudah punya budget, nilai lamanya diganti.
  4. Sistem menampilkan `Budget makan diatur: Rp100.000`.
- **Input salah:**
  - Argumen kurang → `Format: budget <kategori> <nominal>`
  - Nominal bukan angka → `Nominal harus berupa angka`
  - Nominal nol atau negatif → `Nominal harus lebih dari 0`
  - Nominal di atas 1.000.000.000 → `Nominal maksimal Rp1.000.000.000`

### UC06: View Remaining Budget
- **Aktor:** Mahasiswa / anak kos
- **Requirement:** R5
- **Langkah utama:**
  1. Pengguna mengetik `summary` (bagian dari UC04).
  2. Untuk kategori yang punya budget, sistem menampilkan `Budget` dan `Sisa budget`.
  3. Kalau pengeluaran melebihi budget, sisa budget bernilai minus dan sistem
     menampilkan `Peringatan: Budget terlampaui!`.
- **Kondisi lain:**
  - Kategori belum punya budget → hanya total kategori yang ditampilkan
