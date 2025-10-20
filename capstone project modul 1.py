# ===============================
# CAPSTONE PROJECT MODULE 1
# Tema: Warehouse Stock Management System
# ===============================

import pandas as pd
from datetime import datetime

# ===============================
# DATA DUMMY GUDANG (5 BARANG)
# ===============================
warehouse = [
    {
        "id": "BRG001",
        "name": "Monitor",
        "category": "Elektronik",
        "stock": 15,
        "price": 1500000,
        "location": "Rak A1",
        "supplier": "PT Sumber Jaya",
        "date_added": "2025-10-12"
    },
    {
        "id": "BRG002",
        "name": "Keyboard",
        "category": "Aksesoris",
        "stock": 30,
        "price": 350000,
        "location": "Rak B1",
        "supplier": "PT Input Tech",
        "date_added": "2025-10-12"
    },
    {
        "id": "BRG003",
        "name": "Mouse",
        "category": "Aksesoris",
        "stock": 25,
        "price": 200000,
        "location": "Rak B2",
        "supplier": "PT Input Tech",
        "date_added": "2025-10-12"
    },
    {
        "id": "BRG004",
        "name": "Mousepad",
        "category": "Aksesoris",
        "stock": 40,
        "price": 100000,
        "location": "Rak C1",
        "supplier": "PT Data Store",
        "date_added": "2025-10-12"
    },
    {
        "id": "BRG005",
        "name": "Headset",
        "category": "Elektronik",
        "stock": 20,
        "price": 750000,
        "location": "Rak D1",
        "supplier": "PT Audio Sonic",
        "date_added": "2025-10-12"
    }
]


# ===============================
# FUNGSI READ (TAMPIL DATA)
# ===============================
def read_data():
    print("\n=== DAFTAR BARANG DI GUDANG ===")
    if not warehouse:
        print("Belum ada data barang.")
    else:
        df = pd.DataFrame(warehouse)
        df = df[["id", "name", "category", "stock", "price", "location", "supplier", "date_added"]]
        print(df.to_string(index=False))
    input("\nTekan ENTER untuk kembali ke menu utama...")


# ===============================
# FUNGSI CREATE (TAMBAH DATA)
# ===============================
def create_data():
    print("\n=== TAMBAH BARANG BARU ===")
    konfirmasi = input("Apakah Anda yakin ingin menambahkan data baru? (y/n): ").strip().lower()
    if konfirmasi != "y":
        print("Aksi dibatalkan.")
        input("\nTekan ENTER untuk kembali ke menu utama...")
        return

    id_barang = input("Masukkan ID Barang: ").strip().upper()
    for item in warehouse:
        if item["id"] == id_barang:
            print("ID Barang sudah ada.")
            input("\nTekan ENTER untuk kembali ke menu utama...")
            return

    nama = input("Masukkan Nama Barang: ").strip().title()
    kategori = input("Masukkan Kategori Barang: ").strip().title()
    stok_input = input("Masukkan Jumlah Stok: ").strip()
    harga_input = input("Masukkan Harga Barang: ").strip()

    if not stok_input.isdigit() or not harga_input.isdigit():
        print("Input stok dan harga harus berupa angka.")
        input("\nTekan ENTER untuk kembali ke menu utama...")
        return

    stok = int(stok_input)
    harga = int(harga_input)
    lokasi = input("Masukkan Lokasi Barang (contoh: Rak A1): ").strip().title()
    supplier = input("Masukkan Nama Supplier: ").strip().title()
    tanggal = datetime.now().strftime("%Y-%m-%d")

    warehouse.append({
        "id": id_barang,
        "name": nama,
        "category": kategori,
        "stock": stok,
        "price": harga,
        "location": lokasi,
        "supplier": supplier,
        "date_added": tanggal
    })

    print("Barang berhasil ditambahkan!")
    input("\nTekan ENTER untuk kembali ke menu utama...")


# ===============================
# FUNGSI UPDATE (UBAH DATA)
# ===============================
def update_data():
    print("\n=== UBAH DATA BARANG ===")
    konfirmasi = input("Apakah Anda yakin ingin mengubah data barang? (y/n): ").strip().lower()
    if konfirmasi != "y":
        print("Aksi dibatalkan.")
        input("\nTekan ENTER untuk kembali ke menu utama...")
        return

    id_barang = input("Masukkan ID Barang yang ingin diubah: ").strip().upper()
    for item in warehouse:
        if item["id"] == id_barang:
            print(f"\nData ditemukan: {item}")
            kolom = input("Kolom yang ingin diubah (name/category/stock/price/location/supplier): ").strip().lower()

            if kolom not in item or kolom in ["id", "date_added"]:
                print("Kolom tidak valid.")
                input("\nTekan ENTER untuk kembali ke menu utama...")
                return

            new_value = input(f"Masukkan nilai baru untuk {kolom}: ").strip()

            if kolom in ["stock", "price"]:
                if not new_value.isdigit():
                    print("Nilai harus berupa angka.")
                    input("\nTekan ENTER untuk kembali ke menu utama...")
                    return
                item[kolom] = int(new_value)
            else:
                item[kolom] = new_value.title()

            print("Data berhasil diupdate!")
            input("\nTekan ENTER untuk kembali ke menu utama...")
            return

    print("Barang tidak ditemukan.")
    input("\nTekan ENTER untuk kembali ke menu utama...")


# ===============================
# FUNGSI DELETE (HAPUS DATA)
# ===============================
def delete_data():
    print("\n=== HAPUS DATA BARANG ===")
    konfirmasi = input("Apakah Anda yakin ingin menghapus data barang? (y/n): ").strip().lower()
    if konfirmasi != "y":
        print("Aksi dibatalkan.")
        input("\nTekan ENTER untuk kembali ke menu utama...")
        return

    id_barang = input("Masukkan ID Barang yang ingin dihapus: ").strip().upper()
    for item in warehouse:
        if item["id"] == id_barang:
            yakin = input(f"Yakin ingin menghapus {item['name']}? (y/n): ").strip().lower()
            if yakin == "y":
                warehouse.remove(item)
                print("Barang berhasil dihapus!")
            else:
                print("Penghapusan dibatalkan.")
            input("\nTekan ENTER untuk kembali ke menu utama...")
            return

    print("Barang tidak ditemukan.")
    input("\nTekan ENTER untuk kembali ke menu utama...")


# ===============================
# FUNGSI SEARCH (CARI DATA)
# ===============================
def search_data():
    print("\n=== CARI BARANG DI GUDANG ===")
    keyword = input("Masukkan nama atau kategori barang: ").strip().title()

    hasil = []
    for item in warehouse:
        if keyword in item["name"] or keyword in item["category"]:
            hasil.append(item)

    if len(hasil) > 0:
        df = pd.DataFrame(hasil)
        df = df[["id", "name", "category", "stock", "price", "location", "supplier", "date_added"]]
        print("\nHasil pencarian:")
        print(df.to_string(index=False))
    else:
        print("Barang tidak ditemukan.")

    input("\nTekan ENTER untuk kembali ke menu utama...")


# ===============================
# MENU UTAMA
# ===============================
def main_menu():
    while True:
        print("""
====================================
     SISTEM STOK GUDANG SEDERHANA
====================================
1. Tampilkan Data Barang
2. Tambah Barang Baru
3. Ubah Data Barang
4. Hapus Barang
5. Cari Barang
6. Keluar Program
====================================
""")
        pilihan = input("Pilih menu (1-6): ").strip()
        if pilihan == "1":
            read_data()
        elif pilihan == "2":
            create_data()
        elif pilihan == "3":
            update_data()
        elif pilihan == "4":
            delete_data()
        elif pilihan == "5":
            search_data()
        elif pilihan == "6":
            print("Terima kasih telah menggunakan sistem gudang!")
            break
        else:
            print("Pilihan tidak valid, coba lagi.\n")


# ===============================
# EKSEKUSI PROGRAM
# ===============================
if __name__ == "__main__":
    main_menu()
