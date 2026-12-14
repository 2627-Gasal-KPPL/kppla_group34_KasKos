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

![Use case diagram](use_case_diagram.png)
