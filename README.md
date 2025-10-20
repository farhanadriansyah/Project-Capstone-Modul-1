# Warehouse Stock Management System
**Capstone Project – Module 1**  
Dibuat oleh: **Muhammad Farhan Adriansyah**

---

## 📘 Deskripsi Proyek
Warehouse Stock Management System adalah program berbasis **Python** yang digunakan untuk mengelola data stok barang di gudang.  
Program ini dibuat sebagai bagian dari Capstone Project Modul 1 dengan tujuan mempermudah proses **pencatatan, pembaruan, dan pencarian data barang** agar lebih efisien dan terstruktur.

---

## ⚙️ Fitur Utama
Program ini memiliki 5 fitur utama yang bisa dijalankan melalui menu interaktif:

1. **Tampilkan Data Barang (Read)** – Menampilkan seluruh data barang dalam bentuk tabel menggunakan library **Pandas**.  
2. **Tambah Barang Baru (Create)** – Menambahkan data barang baru ke dalam sistem dengan konfirmasi sebelum penyimpanan.  
3. **Ubah Data Barang (Update)** – Mengubah informasi barang yang sudah ada berdasarkan ID.  
4. **Hapus Barang (Delete)** – Menghapus data barang dari daftar stok dengan verifikasi ganda agar lebih aman.  
5. **Cari Barang (Search)** – Mencari barang berdasarkan nama atau kategori.

---

## 🧱 Struktur Data
Semua data disimpan menggunakan **List of Dictionary** bernama `warehouse`,  
yang berisi beberapa field seperti:
- `id` (ID Barang – unik)
- `name` (Nama Barang)
- `category` (Kategori)
- `stock` (Jumlah Stok)
- `price` (Harga Barang)
- `location` (Lokasi di Gudang)
- `supplier` (Nama Supplier)
- `date_added` (Tanggal Ditambahkan)

---

## 📦 Library yang Digunakan
- **pandas** → Untuk menampilkan data dalam bentuk tabel agar lebih rapi.  
- **datetime** → Untuk mencatat tanggal barang ditambahkan secara otomatis.

---

## 🚀 Cara Menjalankan Program
1. Pastikan Python dan Pandas sudah ter-install.
   ```bash
   pip install pandas
