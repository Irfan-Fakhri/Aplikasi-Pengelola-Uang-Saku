import json

saldo = 0
pemasukan = []
pengeluaran = []
FILE_NAME = "data.json"

def load_data():
    global saldo, pemasukan, pengeluaran
    try:
        with open(FILE_NAME, 'r') as f:
            data = json.load(f)
            saldo = data.get("saldo", 0)
            pemasukan = data.get("pemasukan", [])
            pengeluaran = data.get("pengeluaran", [])
    except FileNotFoundError:
        pass

def save_data():
    data = {
        "saldo": saldo,
        "pemasukan": pemasukan,
        "pengeluaran": pengeluaran
    }
    with open(FILE_NAME, 'w') as f:
        json.dump(data, f)

def tambah_pemasukan():
    global saldo
    try:
        jumlah = float(input("Masukkan jumlah pemasukan: "))
        if jumlah > 0:
            saldo += jumlah
            pemasukan.append(jumlah)
            print(f"Pemasukan sebesar {jumlah} berhasil ditambahkan.")
        else:
            print("Jumlah pemasukan harus positif.")
    except ValueError:
        print("Input tidak valid. Masukkan angka.")

def tambah_pengeluaran():
    global saldo
    try:
        jumlah = float(input("Masukkan jumlah pengeluaran: "))
        if jumlah > 0:
            if jumlah <= saldo:
                saldo -= jumlah
                pengeluaran.append(jumlah)
                print(f"Pengeluaran sebesar {jumlah} berhasil ditambahkan.")
            else:
                print("Saldo tidak cukup.")
        else:
            print("Jumlah pengeluaran harus positif.")
    except ValueError:
        print("Input tidak valid. Masukkan angka.")

def lihat_saldo():
    print(f"Saldo saat ini: {saldo}")

def laporan():
    total_pemasukan = sum(pemasukan)
    total_pengeluaran = sum(pengeluaran)
    print("=== Laporan Rekap ===")
    print(f"Total Pemasukan: {total_pemasukan}")
    print(f"Total Pengeluaran: {total_pengeluaran}")
    print(f"Saldo Saat Ini: {saldo}")
    print("\nDetail Pemasukan:")
    for i, p in enumerate(pemasukan, 1):
        print(f"{i}. {p}")
    print("\nDetail Pengeluaran:")
    for i, p in enumerate(pengeluaran, 1):
        print(f"{i}. {p}")

def menu():
    print("\n=== Aplikasi Pengelola Uang Saku ===")
    print("1. Tambah pemasukan")
    print("2. Tambah pengeluaran")
    print("3. Lihat saldo")
    print("4. Laporan")
    print("5. Keluar")

load_data()

while True:
    menu()
    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        tambah_pemasukan()
    elif pilihan == "2":
        tambah_pengeluaran()
    elif pilihan == "3":
        lihat_saldo()
    elif pilihan == "4":
        laporan()
    elif pilihan == "5":
        save_data()
        print("Terima kasih!")
        break
    else:
        print("Pilihan tidak valid")