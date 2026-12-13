"""KasKos: pencatat pengeluaran anak kos di terminal."""
import json
import os
import re
from datetime import date

DATA_FILE = "kaskos.json"
MAX_AMOUNT = 1_000_000_000  # juga mencegah int() gagal pada angka ribuan digit

HELP = """Perintah:
  delete <nomor>                      hapus pengeluaran
  budget <kategori> <nominal>         atur budget bulanan per kategori
  help                                tampilkan daftar perintah
  exit                                keluar"""


def empty_data():
    return {"budgets": {}, "expenses": []}


def is_date(text):
    try:
        date.fromisoformat(text)
        return True
    except (TypeError, ValueError):
        return False


def is_valid(data):
    if not isinstance(data, dict):
        return False
    budgets = data.get("budgets")
    if not isinstance(budgets, dict) or not all(
        type(v) is int and v > 0 for v in budgets.values()
    ):
        return False
    expenses = data.get("expenses")
    return isinstance(expenses, list) and all(
        isinstance(e, dict)
        and is_date(e.get("date"))
        and type(e.get("amount")) is int and e["amount"] > 0
        and isinstance(e.get("category"), str)
        and isinstance(e.get("note"), str)
        for e in expenses
    )


def load_data():
    """R6: baca kaskos.json. File rusak disimpan sebagai .bak supaya tidak tertimpa."""
    if not os.path.exists(DATA_FILE):
        return empty_data()
    try:
        with open(DATA_FILE, encoding="utf-8") as f:
            data = json.load(f)
        if not is_valid(data):
            raise ValueError
        return data
    except ValueError:
        os.replace(DATA_FILE, DATA_FILE + ".bak")
        print("File data rusak, disimpan sebagai kaskos.json.bak. Mulai dengan data kosong")
        return empty_data()


def save_data(data):
    """R6: tulis ke file sementara dulu, supaya kaskos.json tidak setengah tertulis."""
    tmp = DATA_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    os.replace(tmp, DATA_FILE)


def parse_amount(text):
    """Kembalikan (nominal, None) kalau valid, atau (None, pesan error)."""
    if not re.fullmatch(r"-?\d+", text, re.ASCII):
        return None, "Nominal harus berupa angka"
    if len(text.lstrip("-")) > 10:
        return None, "Nominal maksimal Rp1.000.000.000"
    amount = int(text)
    if amount <= 0:
        return None, "Nominal harus lebih dari 0"
    if amount > MAX_AMOUNT:
        return None, "Nominal maksimal Rp1.000.000.000"
    return amount, None


def format_rupiah(amount):
    return "Rp" + f"{amount:,}".replace(",", ".")


def delete_expense(data, args):
    """R3"""
    if len(args) != 1 or not re.fullmatch(r"\d+", args[0], re.ASCII):
        return "Nomor harus berupa angka"
    expenses = data["expenses"]
    number = int(args[0]) if len(args[0]) <= 10 else 0
    if not 1 <= number <= len(expenses):
        return "Pengeluaran tidak ditemukan"
    expenses.pop(number - 1)
    save_data(data)
    return f"Pengeluaran {number} dihapus"


def set_budget(data, args):
    """R5"""
    if len(args) != 2:
        return "Format: budget <kategori> <nominal>"
    amount, error = parse_amount(args[1])
    if error:
        return error
    category = args[0].lower()
    data["budgets"][category] = amount
    save_data(data)
    return f"Budget {category} diatur: {format_rupiah(amount)}"


def main():
    data = load_data()
    commands = {
        "delete": lambda args: delete_expense(data, args),
        "budget": lambda args: set_budget(data, args),
        "help": lambda args: HELP,
    }
    print("KasKos. Ketik help untuk melihat daftar perintah.")
    while True:
        try:
            line = input("> ")
        except (EOFError, KeyboardInterrupt):
            print("\nSampai jumpa!")
            return
        parts = line.split()
        if not parts:
            continue
        command, args = parts[0].lower(), parts[1:]
        if command == "exit":
            print("Sampai jumpa!")
            return
        if command not in commands:
            print("Perintah tidak dikenal. Ketik help untuk melihat daftar perintah")
            continue
        try:
            print(commands[command](args))
        except OSError as e:
            print(f"Gagal menyimpan data: {e}")


if __name__ == "__main__":
    main()
