# Design: KasKos

## 1. Arsitektur Aplikasi

KasKos merupakan aplikasi berbasis Command Line Interface (CLI)
yang menggunakan Python. Data pengeluaran dan budget disimpan
secara lokal menggunakan file JSON.

Aplikasi terdiri dari tiga bagian utama:
- CLI: menerima perintah dan menampilkan hasil kepada pengguna.
- Business Logic: memproses pengeluaran dan budget.
- Data Storage: menyimpan dan memuat data dari file JSON.

## 2. Diagram Arsitektur

```mermaid
flowchart TD
    A[Pengguna] <--> B[Command Line Interface]
    B <--> C[Business Logic]
    C <--> D[Data Storage]
    D <--> E[kaskos.json]
```

## 3. Struktur Data

Data disimpan dalam format JSON yang terdiri dari budgets
dan expenses.

```json
{
  "budgets": {
    "makan": 100000
  },
  "expenses": [
    {
      "date": "2026-12-14",
      "amount": 15000,
      "category": "makan",
      "note": "nasi ayam"
    }
  ]
}
```

## 4. Desain Fungsi

| Fungsi | Kegunaan | Requirement |
|--------|----------|-------------|
| main() | Menjalankan aplikasi dan menerima perintah | - |
| add_expense() | Menambahkan pengeluaran baru | R1 |
| list_expenses() | Menampilkan daftar pengeluaran | R2 |
| delete_expense() | Menghapus pengeluaran | R3 |
| summary() | Menghitung pengeluaran dan sisa budget bulanan | R4, R5 |
| set_budget() | Mengatur budget per kategori | R5 |
| load_data() | Membaca data dari file JSON | R6 |
| save_data() | Menyimpan data ke file JSON | R6 |
| empty_data() | Membuat struktur data kosong | R6 |
| is_date() | Memvalidasi tanggal | R6 |
| is_valid() | Memvalidasi struktur data | R6 |
| parse_amount() | Memvalidasi nominal | R1, R5 |
| format_rupiah() | Mengubah nominal ke format rupiah | R1-R5 |

## 5. Alur Program

```mermaid
flowchart TD
    A([Mulai]) --> B[Load Data]
    B --> C[Input Perintah]
    C --> D{Jenis Perintah}
    D -->|add| E[Tambah Pengeluaran]
    D -->|list| F[Tampilkan Pengeluaran]
    D -->|delete| G[Hapus Pengeluaran]
    D -->|summary| H[Tampilkan Ringkasan]
    D -->|budget| I[Atur Budget]
    D -->|help| J[Tampilkan Bantuan]
    D -->|exit| K([Selesai])
    D -->|Tidak dikenal| M[Tampilkan Error]
    E --> L[Simpan Data]
    G --> L
    I --> L
    L --> C
    F --> C
    H --> C
    J --> C
    M --> C
```

## 6. Validasi dan Error Handling

- Nominal harus berupa angka lebih dari nol.
- Nominal maksimal Rp1.000.000.000.
- Nomor pengeluaran harus tersedia sebelum dihapus.
- Perintah yang tidak dikenal menampilkan pesan error.
- File JSON yang rusak dicadangkan sebagai file .bak.
- Penyimpanan menggunakan file sementara untuk mengurangi
  risiko kerusakan data.
- Pengeluaran dan budget dimuat kembali saat aplikasi dibuka.

## 7. Daftar Command

| Command | Kegunaan | Contoh |
|---------|----------|--------|
| `add <nominal> <kategori> <catatan>` | Mencatat pengeluaran baru | `add 15000 makan Nasi padang` |
| `list` | Menampilkan semua pengeluaran | `list` |
| `delete <nomor>` | Menghapus pengeluaran sesuai nomor di `list` | `delete 2` |
| `summary` | Menampilkan total bulan ini per kategori dan sisa budget | `summary` |
| `budget <kategori> <nominal>` | Mengatur budget bulanan per kategori | `budget makan 100000` |
| `help` | Menampilkan daftar perintah | `help` |
| `exit` | Keluar dari aplikasi | `exit` |

Nominal ditulis sebagai bilangan bulat tanpa titik, lebih dari 0
dan maksimal 1.000.000.000. Kategori disimpan dalam huruf kecil.
