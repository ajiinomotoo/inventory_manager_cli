# ==================================================
# FUNGSI PEMBANTU
# ==================================================
# FUNGSI VALIDASI INPUT ANGKA
# ==================================================


def input_int(pesan):
    """
    Fungsi untuk meminta input angka dari user.
    Fungsi ini akan terus meminta input sampai
    user memasukkan angka yang valid (bisa diubah ke int).

    Parameter:
    - pesan: string, pesan yang ditampilkan saat meminta input.
    """

    # while True artinya perulangan tak terbatas
    # digunakan agar input diulang terus sampai valid
    while True:
        try:
            # input(pesan) → menampilkan pesan ke user dan menerima input dalam bentuk string
            # int(...) → mencoba mengubah string input menjadi bilangan bulat (integer)
            nilai = int(input(pesan))

            # jika konversi berhasil, return mengembalikan nilai ke pemanggil fungsi
            return nilai

        except ValueError:
            # blok except dijalankan jika terjadi error ValueError
            # ValueError muncul ketika string tidak bisa dikonversi ke integer
            print("Input harus berupa angka. Coba lagi.")


# ==================================================
# FUNGSI CARI PRODUK BERDASARKAN KODE
# ==================================================


def cari_produk(data_produk, kode):
    """
    Fungsi untuk mencari produk berdasarkan kode produk.

    Parameter:
    - data_produk: list yang berisi data semua produk.
    - kode: string, kode produk yang ingin dicari.

    Mengembalikan:
    - produk (dictionary) jika ditemukan,
    - None jika tidak ditemukan.
    """

    # Loop semua produk yang ada di dalam list data_produk
    # 'for p in data_produk' artinya setiap elemen (dictionary produk) dalam list akan diakses satu per satu
    for p in data_produk:
        # Mengecek apakah kode produk (p["kode"]) sama dengan kode yang dicari (parameter kode)
        if p["kode"] == kode:
            # Jika cocok, langsung return dictionary produk tersebut ke pemanggil fungsi
            return p

    # Jika loop selesai dan tidak ada produk yang cocok, fungsi mengembalikan None
    return None


# ==================================================
# FUNGSI FORMAT RUPIAH
# ==================================================


def format_rupiah(nominal):
    """
    Mengubah angka menjadi format Rupiah.
    Contoh: 1000000 -> Rp1.000.000,00

    Parameter:
    - nominal: int, jumlah uang yang akan diformat.
    """

    # Gunakan f-string dengan format specifier :, untuk menambahkan pemisah ribuan
    # Contoh: 1000000 -> "1,000,000"
    rupiah = f"{nominal:,}"

    # replace(",", ".") → mengganti koma menjadi titik
    # karena format Indonesia menggunakan titik sebagai pemisah ribuan
    rupiah = rupiah.replace(",", ".")

    # Tambahkan prefix "Rp" di depan dan suffix ",00" di belakang
    # sehingga hasil akhir sesuai format Rupiah
    return f"Rp{rupiah},00"


# ==================================================
# FUNGSI FORMAT LABEL DENGAN SPASI
# ==================================================


def spasi_label(spasi):
    # f-string dengan {spasi:<25} artinya teks spasi diratakan ke kiri
    # dengan lebar 25 karakter, lalu ditambahkan " : " di belakang
    # Contoh: spasi_label("Masukkan kode") -> "Masukkan kode           : "
    return f"{spasi:<25} : "


# ==================================================
# FUNGSI UTAMA
# ==================================================


# ==================================================
# FUNGSI TAMBAH PRODUK
# ==================================================
def tambah_produk(data_produk):
    """
    Fungsi untuk menambah satu produk ke dalam list data_produk.

    Parameter:
    - data_produk: list yang berisi data semua produk.
      List ini dikirim dari main.py.
    """

    # Menampilkan judul menu "Tambah Produk Baru" dengan baris kosong di depan
    print("\n=== Tambah Produk Baru ===")

    # Meminta input kode produk dari user
    # spasi_label("Masukkan kode produk") → membuat label rapi
    # .strip() → menghapus spasi di awal/akhir input
    kode = input(spasi_label("Masukkan kode produk")).strip()

    # Mengecek apakah kode produk sudah ada
    # Jika cari_produk(...) mengembalikan produk (bukan None), berarti kode sudah dipakai
    if cari_produk(data_produk, kode) is not None:
        print("Kode produk sudah digunakan.")
        return  # keluar dari fungsi tanpa menambah produk baru

    # Meminta input nama produk dari user
    # .strip() → hapus spasi berlebih
    # .title() → ubah huruf pertama tiap kata jadi kapital (contoh: "mie goreng" → "Mie Goreng")
    nama = input(spasi_label("Masukkan nama produk")).strip().title()

    # Meminta input harga dan stok produk
    # input_int(...) → memastikan input berupa angka valid
    harga = input_int(spasi_label("Masukkan harga produk"))
    stok = input_int(spasi_label("Masukkan stok produk"))

    # Membuat dictionary untuk menyimpan data satu produk
    # Struktur: {"kode": ..., "nama": ..., "harga": ..., "stok": ...}
    produk = {"kode": kode, "nama": nama, "harga": harga, "stok": stok}

    # Menambahkan dictionary produk ke dalam list data_produk
    data_produk.append(produk)

    # Menampilkan pesan konfirmasi bahwa produk berhasil ditambahkan
    print("Produk berhasil ditambahkan.")


# ==================================================
# FUNGSI TAMPILKAN PRODUK
# ==================================================


def tampilkan_produk(data_produk):
    """
    Fungsi untuk menampilkan semua produk.

    Parameter:
    - data_produk: list produk yang dikirim dari main.py.
    """

    # Menampilkan judul menu "Daftar Produk" dengan baris kosong di depan
    print("\n=== Daftar Produk ===")

    # Mengecek apakah list data_produk kosong
    # len(data_produk) → menghitung jumlah elemen dalam list
    if len(data_produk) == 0:
        print("Belum ada produk yang tersimpan.")
        return  # keluar dari fungsi jika tidak ada produk

    # Menampilkan header tabel dengan format kolom
    # {'Kode':<10} → teks "Kode" rata kiri dengan lebar 10 karakter
    # {'Nama':<12} → teks "Nama" rata kiri dengan lebar 12 karakter
    # {'Harga':>18} → teks "Harga" rata kanan dengan lebar 18 karakter
    # {'Stok':>13} → teks "Stok" rata kanan dengan lebar 13 karakter
    print(f"{'Kode':<10}   {'Nama':<12}   {'Harga':>18}   {'Stok':>13}")

    # Cetak garis pemisah sepanjang 62 karakter
    print("-" * 62)

    # Loop semua produk dalam list data_produk
    for p in data_produk:
        # p adalah dictionary produk, misalnya {"kode": "1", "nama": "Mie Goreng", "harga": 3000, "stok": 100}

        # Mengubah harga produk menjadi format Rupiah dengan fungsi format_rupiah
        harga_rp = format_rupiah(p['harga'])

        # Menampilkan data produk dalam format tabel
        # p['kode'] → kode produk
        # p['nama'] → nama produk
        # harga_rp → harga produk dalam format Rupiah
        # p['stok'] → stok produk
        print(
            f"{p['kode']:<10}   {p['nama']:<12}   {harga_rp:>18}   {p['stok']:>13}"
        )


# ==================================================
# FUNGSI UPDATE STOK (BARANG MASUK)
# ==================================================


def update_stok_masuk(data_produk):
    """
    Fungsi ini digunakan untuk menambah stok produk
    berdasarkan kode produk yang dimasukkan user.
    """

    # Menampilkan judul menu "Update Stok (Barang Masuk)" dengan baris kosong di depan
    print("\n=== Update Stok (Barang Masuk) ===")

    # Meminta input kode produk dari user
    # spasi_label("Masukkan kode produk") → membuat label rapi
    # .strip() → menghapus spasi di awal/akhir input
    kode_cari = input(spasi_label("Masukkan kode produk")).strip()

    # Mencari produk berdasarkan kode menggunakan helper function cari_produk
    produk = cari_produk(data_produk, kode_cari)

    # Jika produk tidak ditemukan (cari_produk mengembalikan None)
    if produk is None:
        print("Produk dengan kode tersebut tidak ditemukan.")
        return  # keluar dari fungsi

    # Menampilkan informasi produk yang ditemukan
    # spasi_label digunakan agar label rata kiri dengan lebar tertentu
    print(f"{spasi_label('Produk')}{produk['nama']}")
    print(f"{spasi_label('Stok saat ini')}{produk['stok']}")

    # Meminta input jumlah barang masuk dari user
    # input_int memastikan input berupa angka valid
    jumlah = input_int(spasi_label("Masukkan jumlah barang masuk: "))

    # Validasi: jumlah tidak boleh nol atau negatif
    if jumlah <= 0:
        print("Jumlah harus lebih dari nol.")
        return  # keluar dari fungsi jika invalid

    # Menambahkan stok lama dengan jumlah barang masuk
    produk["stok"] = produk["stok"] + jumlah

    # Menampilkan pesan konfirmasi dan stok terbaru
    print("Stok berhasil diperbarui.")
    print(f"{spasi_label('Stok sekarang')}{produk['stok']}")


# ==================================================
# FUNGSI CATAT PENJUALAN (BARANG KELUAR)
# ==================================================


def catat_penjualan(data_produk, data_transaksi):
    """
    Fungsi ini digunakan untuk mencatat penjualan produk
    berdasarkan kode produk yang dimasukkan user.
    """

    # Menampilkan judul menu "Catat Penjualan (Barang Keluar)" dengan baris kosong di depan
    print("\n=== Catat Penjualan (Barang Keluar) ===")

    # Meminta input kode produk dari user
    kode_cari = input("Masukkan kode produk: ")

    # Variabel penanda untuk mengecek apakah produk ditemukan
    produk_ditemukan = False

    # Loop semua produk dalam list data_produk
    for p in data_produk:
        # p adalah dictionary produk, misalnya {"kode": "1", "nama": "Mie Goreng", "harga": 3000, "stok": 100}

        # Mengubah harga produk menjadi format Rupiah
        harga_rp = format_rupiah(p['harga'])

        # Mengecek apakah kode produk sama dengan input user
        if p["kode"] == kode_cari:
            produk_ditemukan = True  # tandai bahwa produk ditemukan

            # Menampilkan detail produk
            print(f"Produk : {p['nama']}")
            print(f"Harga  : {harga_rp}")
            print(f"Stok   : {p['stok']}")

            # Meminta input jumlah barang yang terjual
            jumlah = int(input("Masukkan jumlah terjual: "))

            # Validasi stok: jika jumlah terjual lebih besar dari stok, penjualan gagal
            if jumlah > p["stok"]:
                print("Stok tidak cukup. Penjualan dibatalkan.")
                break  # keluar dari loop

            # Jika stok cukup, kurangi stok sesuai jumlah terjual
            p["stok"] = p["stok"] - jumlah

            # Hitung total harga transaksi
            total_harga = p["harga"] * jumlah

            # Buat dictionary transaksi untuk menyimpan detail penjualan
            transaksi = {
                "kode": p["kode"],  # kode produk yang dijual
                "nama": p["nama"],  # nama produk yang dijual
                "jumlah": jumlah,  # jumlah terjual
                "total": total_harga  # total harga yang harus dibayar
            }

            # Simpan transaksi ke list data_transaksi
            data_transaksi.append(transaksi)

            # Menampilkan pesan konfirmasi dan detail transaksi
            print("Penjualan berhasil dicatat.")
            print(f"Total bayar : {format_rupiah(total_harga)}")
            print(f"Stok sisa   : {p['stok']}")

            break  # hentikan loop karena produk sudah ditemukan

    # Jika setelah loop produk tidak ditemukan
    if produk_ditemukan == False:
        print("Produk dengan kode tersebut tidak ditemukan.")


# ==================================================
# FUNGSI TAMPILKAN SEMUA TRANSAKSI
# ==================================================


def tampilkan_transaksi(data_transaksi):
    """
    Fungsi untuk menampilkan semua transaksi penjualan.

    Parameter:
    - data_transaksi: list transaksi yang dikirim dari main.py.
    """
    print("\n=== Daftar Transaksi Penjualan ===")

    # Jika belum ada transaksi, tampilkan pesan
    if len(data_transaksi) == 0:
        print("Belum ada transaksi yang tercatat.")
        return

    #Header tabel transaksi
    print(f"{'No':<4} {'Kode':<10} {'Nama':<20} {'Jumlah':<8} {'Total':>15}")
    print("-" * 62)

    # enumerate digunakan untuk memberi nomor urut transaksi (mulai dari 1)
    for i, t in enumerate(data_transaksi, start=1):
        # Menampilkan format Rupiah untuk total
        total_rp = format_rupiah(t['total'])
        print(
            f"{i:<4} {t['kode']:<10} {t['nama']:<20} {t['jumlah']:>4} {total_rp:>19}"
        )


# ==================================================
# FUNGSI TAMPILKAN SEMUA TRANSAKSI
# ==================================================


def tampilkan_transaksi(data_transaksi):
    """
    Fungsi untuk menampilkan semua transaksi penjualan.

    Parameter:
    - data_transaksi: list transaksi yang dikirim dari main.py.
    """

    # Menampilkan judul menu "Daftar Transaksi Penjualan" dengan baris kosong di depan
    print("\n=== Daftar Transaksi Penjualan ===")

    # Mengecek apakah list data_transaksi kosong
    # len(data_transaksi) → menghitung jumlah elemen dalam list
    if len(data_transaksi) == 0:
        print("Belum ada transaksi yang tercatat.")
        return  # keluar dari fungsi jika tidak ada transaksi

    # Menampilkan header tabel transaksi dengan format kolom
    # {'No':<4} → teks "No" rata kiri dengan lebar 4 karakter
    # {'Kode':<10} → teks "Kode" rata kiri dengan lebar 10 karakter
    # {'Nama':<20} → teks "Nama" rata kiri dengan lebar 20 karakter
    # {'Jumlah':<8} → teks "Jumlah" rata kiri dengan lebar 8 karakter
    # {'Total':>15} → teks "Total" rata kanan dengan lebar 15 karakter
    print(f"{'No':<4} {'Kode':<10} {'Nama':<20} {'Jumlah':<8} {'Total':>15}")

    # Cetak garis pemisah sepanjang 62 karakter
    print("-" * 62)

    # Loop semua transaksi dalam list data_transaksi
    # enumerate digunakan untuk memberi nomor urut transaksi (mulai dari 1)
    for i, t in enumerate(data_transaksi, start=1):
        # t adalah dictionary transaksi, misalnya {"kode": "1", "nama": "Mie Goreng", "jumlah": 2, "total": 6000}

        # Mengubah total transaksi menjadi format Rupiah
        total_rp = format_rupiah(t['total'])

        # Menampilkan data transaksi dalam format tabel
        # i → nomor urut transaksi
        # t['kode'] → kode produk
        # t['nama'] → nama produk
        # t['jumlah'] → jumlah terjual
        # total_rp → total harga dalam format Rupiah
        print(
            f"{i:<4} {t['kode']:<10} {t['nama']:<20} {t['jumlah']:>4} {total_rp:>19}"
        )


# ==================================================
# FUNGSI PRODUK TERLARIS
# ==================================================


def produk_terlaris(data_transaksi):
    """
    Menampilkan produk terlaris berdasarkan jumlah terjual.
    Data diambil dari list data_transaksi.
    """

    # Menampilkan judul menu "Produk Terlaris" dengan baris kosong di depan
    print("\n=== Produk Terlaris ===")

    # Mengecek apakah list data_transaksi kosong
    # len(data_transaksi) → menghitung jumlah elemen dalam list
    if len(data_transaksi) == 0:
        print("Belum ada transaksi penjualan.")
        return  # keluar dari fungsi jika tidak ada transaksi

    # Membuat dictionary untuk menyimpan jumlah terjual per produk
    # Format: {kode_produk: total_jumlah_terjual}
    total_terjual = {}

    # Loop semua transaksi dalam list data_transaksi
    for t in data_transaksi:
        # t adalah dictionary transaksi, misalnya {"kode": "1", "nama": "Mie Goreng", "jumlah": 2, "total": 6000}

        kode = t['kode']  # kode produk dari transaksi
        jumlah = t['jumlah']  # jumlah terjual dari transaksi

        # total_terjual.get(kode, 0) → ambil nilai jumlah terjual untuk kode tertentu
        # jika kode belum ada di dictionary, default-nya 0
        # lalu tambahkan jumlah terjual dari transaksi saat ini
        total_terjual[kode] = total_terjual.get(kode, 0) + jumlah

    # Ambil kode produk dengan jumlah terjual terbesar
    # max(..., key=total_terjual.get) → mencari key dengan value terbesar
    kode_terlaris = max(total_terjual, key=total_terjual.get)

    # Ambil jumlah terjual terbanyak dari dictionary total_terjual
    jumlah_terlaris = total_terjual[kode_terlaris]

    # Cari nama produk dari transaksi (ambil yang pertama cocok dengan kode_terlaris)
    nama_terlaris = ""
    for t in data_transaksi:
        if t['kode'] == kode_terlaris:
            nama_terlaris = t['nama']
            break  # berhenti setelah menemukan nama produk

    # Menampilkan produk terlaris beserta kode dan jumlah terjual
    print(f"Produk terlaris : {nama_terlaris} ({kode_terlaris})")
    print(f"Total terjual   : {jumlah_terlaris}")


# ==================================================
# FUNGSI PRODUK TERSISA STOK HAMPIR HABIS
# ==================================================


def stok_hampir_habis(data_produk):
    """
    Menampilkan produk yang stoknya kecil (hampir habis).
    Kriteria: stok <= 3 (bisa kamu ubah sesuai kebutuhan).
    """

    # Menampilkan judul menu "Produk Stok Hampir Habis" dengan baris kosong di depan
    print("\n=== Produk Stok Hampir Habis ===")

    # Mengecek apakah list data_produk kosong
    # len(data_produk) → menghitung jumlah elemen dalam list
    if len(data_produk) == 0:
        print("Belum ada produk.")
        return  # keluar dari fungsi jika tidak ada produk

    # Menentukan batas stok yang dianggap hampir habis
    batas = 3  # stok <= 3 dianggap hampir habis

    # Membuat list kosong untuk menampung produk yang stoknya <= batas
    hampir_habis = []
    for p in data_produk:
        # p adalah dictionary produk, misalnya {"kode": "1", "nama": "Mie Goreng", "harga": 3000, "stok": 2}
        if p['stok'] <= batas:
            # Jika stok produk lebih kecil atau sama dengan batas, tambahkan ke list hampir_habis
            hampir_habis.append(p)

    # Mengecek apakah ada produk yang stoknya hampir habis
    if len(hampir_habis) == 0:
        print("Tidak ada produk yang stoknya hampir habis.")
        return  # keluar dari fungsi jika tidak ada produk yang memenuhi kriteria

    # Menampilkan header tabel untuk daftar produk yang stoknya hampir habis
    # {'Kode':<10} → teks "Kode" rata kiri dengan lebar 10 karakter
    # {'Nama':<20} → teks "Nama" rata kiri dengan lebar 20 karakter
    # {'Stok':<10} → teks "Stok" rata kiri dengan lebar 10 karakter
    print(f"{'Kode':<10} {'Nama':<20} {'Stok':<10}")

    # Cetak garis pemisah sepanjang 40 karakter
    print("-" * 40)

    # Loop semua produk dalam list hampir_habis dan tampilkan datanya
    for p in hampir_habis:
        # Menampilkan kode, nama, dan stok produk dengan format tabel
        print(f"{p['kode']:<10} {p['nama']:<20} {p['stok']:<10}")


# ==================================================
# FUNGSI HAPUS PRODUK
# ==================================================


def hapus_produk(data_produk):
    """
    Menghapus produk dari data_produk berdasarkan kode produk yang dimasukkan user.
    """

    # Menampilkan judul menu "Hapus Produk" dengan baris kosong di depan
    print("\n=== Hapus Produk ===")

    # Mengecek apakah list data_produk kosong
    # len(data_produk) → menghitung jumlah elemen dalam list
    if len(data_produk) == 0:
        print("Belum ada produk yang tersimpan.")
        return  # keluar dari fungsi jika tidak ada produk

    # Meminta input kode produk dari user
    # .strip() → menghapus spasi di awal/akhir input
    kode_cari = input("Masukkan kode produk yang ingin dihapus: ").strip()

    # Mencari produk berdasarkan kode menggunakan helper function cari_produk
    produk = cari_produk(data_produk, kode_cari)

    # Jika produk tidak ditemukan (cari_produk mengembalikan None)
    if produk is None:
        print("Produk dengan kode tersebut tidak ditemukan.")
        return  # keluar dari fungsi

    # Menyimpan nama produk ke variabel untuk ditampilkan setelah dihapus
    nama = produk["nama"]

    # Menghapus produk dari list data_produk
    # .remove(produk) → menghapus elemen dictionary produk dari list
    data_produk.remove(produk)

    # Menampilkan pesan konfirmasi bahwa produk berhasil dihapus
    print(f"Produk '{nama}' dengan kode '{kode_cari}' berhasil dihapus.")
