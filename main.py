# Import fungsi dari file fungsi.py
# Artinya: kita mengambil semua fungsi yang sudah dibuat di fungsi.py
# supaya bisa dipakai di file main.py
from fungsi import (
    tambah_produk,  # fungsi untuk menambah produk baru
    tampilkan_produk,  # fungsi untuk menampilkan daftar produk
    update_stok_masuk,  # fungsi untuk menambah stok barang masuk
    catat_penjualan,  # fungsi untuk mencatat penjualan barang keluar
    tampilkan_transaksi,  # fungsi untuk menampilkan semua transaksi penjualan
    laporan_penjualan,  # fungsi untuk menampilkan ringkasan laporan penjualan
    produk_terlaris,  # fungsi untuk menampilkan produk terlaris
    stok_hampir_habis,  # fungsi untuk menampilkan produk dengan stok hampir habis
    hapus_produk  # fungsi untuk menghapus produk dari daftar
)

# List kosong untuk menyimpan semua produk.
# List ini akan dikirim ke fungsi-fungsi di fungsi.py.
# Contoh isi nanti: [{"kode": "1", "nama": "Mie Goreng", "harga": 3000, "stok": 100}]
data_produk = []

# List kosong untuk menyimpan transaksi penjualan.
# Contoh isi nanti: [{"kode": "1", "nama": "Mie Goreng", "jumlah": 2, "total": 6000}]
data_transaksi = []


def tampilkan_menu():
    """
    Menampilkan menu utama ke layar.
    Fungsi ini hanya bertugas mencetak daftar pilihan menu,
    tidak menerima input dan tidak mengembalikan nilai.
    """

    # Menampilkan judul menu utama dengan baris kosong di depan
    print("\n=== MENU UTAMA ===")

    # Menampilkan daftar pilihan menu
    print("1. Tambah Produk")
    print("2. Lihat Produk")
    print("3. Update Stok (Barang Masuk)")
    print("4. Catat Penjualan (Barang Keluar)")
    print("5. Lihat Transaksi Penjualan")
    print("6. Laporan Penjualan")
    print("7. Produk Terlaris")
    print("8. Stok Hampir Habis")
    print("9. Hapus Produk")
    print("10. Keluar")


# ================
# LOOP UTAMA PROGRAM
# ================

while True:
    # while True → membuat loop tak terbatas.
    # Program akan terus menampilkan menu dan menangani input
    # sampai kita memanggil break untuk keluar.

    # Tampilkan pilihan menu ke layar (memanggil fungsi yang sudah kamu definisikan di atas)
    tampilkan_menu()

    # Meminta input dari user untuk memilih menu.
    # input(...) mengembalikan string, jadi kita bandingkan sebagai string ("1", "2", dst.)
    pilihan = input("Pilih menu (1-10): ")

    # Mengecek nilai 'pilihan' dan menjalankan aksi sesuai menu.
    # Struktur if-elif-else memastikan hanya satu cabang dijalankan.
    if pilihan == "1":
        # Menu 1: Tambah Produk
        # Memanggil fungsi tambah_produk dan mengirim list data_produk (by reference).
        # Fungsi tersebut akan menambahkan dictionary produk ke dalam list.
        tambah_produk(data_produk)

    elif pilihan == "2":
        # Menu 2: Tampilkan semua produk
        tampilkan_produk(data_produk)

    elif pilihan == "3":
        # Menu 3: Update stok (barang masuk)
        update_stok_masuk(data_produk)

    elif pilihan == "4":
        # Menu 4: Catat penjualan (barang keluar)
        # Mengirim kedua list: data_produk (untuk cek/kurangi stok) dan data_transaksi (untuk catat transaksi).
        catat_penjualan(data_produk, data_transaksi)

    elif pilihan == "5":
        # Menu 5: Tampilkan semua transaksi
        tampilkan_transaksi(data_transaksi)

    elif pilihan == "6":
        # Menu 6: Laporan penjualan (total transaksi & omzet)
        laporan_penjualan(data_transaksi)

    elif pilihan == "7":
        # Menu 7: Produk terlaris
        produk_terlaris(data_transaksi)

    elif pilihan == "8":
        # Menu 8: Produk dengan stok hampir habis (<= batas)
        stok_hampir_habis(data_produk)

    elif pilihan == "9":
        # Menu 9: Hapus produk berdasarkan kode
        hapus_produk(data_produk)

    elif pilihan == "10":
        # Menu 10: Keluar dari program
        print("Program selesai. Terima kasih.")
        break  # Menghentikan while True → keluar dari loop → program berakhir.

    else:
        # Jika user memasukkan selain "1" sampai "10", berikan pesan error.
        print("Pilihan tidak valid, silakan coba lagi.")
