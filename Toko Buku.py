# PROGRAM TOKO BUKU SEDERHANA

akun = {"username": "adminbukuegiluy", "password": "789"}

buku_toko = [
    {"judul": "Novel 3 Years", "harga": 50000, "stok": 5},
    {"judul": "Buku Cara Hidup dengan Tenang", "harga": 45000, "stok": 3},
    {"judul": "Buku Sastra Indonesia", "harga": 40000, "stok": 4}
]


# ---------- LOGIN ----------
def sistem_login():

    print("=== LOGIN TOKO BUKU ===")

    while True:

        user = input("Username : ")
        pw = input("Password : ")

        if user == akun["username"] and pw == akun["password"]:
            print("Login berhasil!\n")
            return
        else:
            print("Login gagal, coba lagi.\n")


# ---------- MENAMPILKAN BUKU ----------
def lihat_buku():

    print("\n=== DAFTAR BUKU ===")

    if len(buku_toko) == 0:
        print("Belum ada buku.")
        return

    for i in range(len(buku_toko)):
        b = buku_toko[i]
        print(i+1, "-", b["judul"], "| Harga:", b["harga"], "| Stok:", b["stok"])


# ---------- TAMBAH BUKU ----------
def tambah_buku():

    judul = input("Judul buku : ")
    harga = int(input("Harga buku : "))
    stok = int(input("Stok buku : "))

    data = {
        "judul": judul,
        "harga": harga,
        "stok": stok
    }

    buku_toko.append(data)

    print("Buku berhasil ditambahkan.")


# ---------- EDIT BUKU ----------
def edit_buku():

    lihat_buku()

    if len(buku_toko) == 0:
        return

    nomor = int(input("Nomor buku yang ingin diedit: ")) - 1

    if nomor >= 0 and nomor < len(buku_toko):

        judul = input("Judul baru : ")
        harga = int(input("Harga baru : "))
        stok = int(input("Stok baru : "))

        buku_toko[nomor]["judul"] = judul
        buku_toko[nomor]["harga"] = harga
        buku_toko[nomor]["stok"] = stok

        print("Data buku berhasil diubah.")

    else:
        print("Nomor tidak ditemukan.")


# ---------- HAPUS BUKU ----------
def hapus_buku():

    lihat_buku()

    if len(buku_toko) == 0:
        return

    nomor = int(input("Nomor buku yang ingin dihapus: ")) - 1

    if nomor >= 0 and nomor < len(buku_toko):

        buku = buku_toko.pop(nomor)
        print("Buku", buku["judul"], "dihapus dari toko.")

    else:
        print("Pilihan salah.")


# ---------- BELI BUKU ----------
def beli_buku():

    lihat_buku()

    if len(buku_toko) == 0:
        return

    nomor = int(input("Pilih buku yang ingin dibeli: ")) - 1

    if nomor >= 0 and nomor < len(buku_toko):

        jumlah = int(input("Jumlah beli: "))

        if jumlah <= buku_toko[nomor]["stok"]:

            total = jumlah * buku_toko[nomor]["harga"]
            buku_toko[nomor]["stok"] -= jumlah

            print("\n===== STRUK PEMBELIAN =====")
            print("Buku :", buku_toko[nomor]["judul"])
            print("Jumlah :", jumlah)
            print("Total :", total)

        else:
            print("Stok tidak cukup.")

    else:
        print("Buku tidak ditemukan.")


# ---------- CARI BUKU ----------
def cari_buku():

    kata = input("Masukkan judul buku yang dicari: ").lower()

    ditemukan = False

    for b in buku_toko:
        if kata in b["judul"].lower():
            print("Ditemukan:", b["judul"], "| Harga:", b["harga"], "| Stok:", b["stok"])
            ditemukan = True

    if not ditemukan:
        print("Buku tidak ditemukan.")


# ---------- MENU ----------
def menu_toko():

    while True:

        print("\n===== MENU TOKO =====")
        print("1. Lihat Buku")
        print("2. Tambah Buku")
        print("3. Edit Buku")
        print("4. Hapus Buku")
        print("5. Beli Buku")
        print("6. Cari Buku")
        print("7. Keluar")

        pilih = input("Pilih menu: ")

        if pilih == "1":
            lihat_buku()

        elif pilih == "2":
            tambah_buku()

        elif pilih == "3":
            edit_buku()

        elif pilih == "4":
            hapus_buku()

        elif pilih == "5":
            beli_buku()

        elif pilih == "6":
            cari_buku()

        elif pilih == "7":
            print("Terima kasih sudah menggunakan program.")
            break

        else:
            print("Menu tidak tersedia.")


# ---------- PROGRAM UTAMA ----------
sistem_login()
menu_toko()

print("Program selesai.")