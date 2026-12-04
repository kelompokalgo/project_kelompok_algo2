# Aplikasi Daftar Tugas - Kelompok 2 FICT-1B
# Fitur: tambah tugas dan tampilkan tugas (Dhea Anita)
daftar_tugas = []
status_selesai = []

# === Dhea Anita : Driver - Tambah & Tampil ===
def tambah_tugas():
    judul = input("Masukkan judul tugas: ")
    if not validasi_judul(judul):
        return
    daftar_tugas.append(judul)
    status_selesai.append(False)
    print("Tugas berhasil ditambahkan!")

def tampilkan_tugas():
    if not daftar_tugas:
        print("Belum ada tugas.")
        return
    print("\n--- Daftar Tugas ---")
    for i in range(len(daftar_tugas)):
        status = "[Selesai]" if status_selesai[i] else "[Belum]"
        print(f"{i+1}. {status} {daftar_tugas[i]}")

# === Nadia Aprilia : Navigator - Validasi & Tandai Selesai ===
def validasi_judul(judul):
    if judul is None or judul.strip() == "":
        print("Validasi Gagal: Judul tugas tidak boleh kosong!")
        return False
    return True

def tandai_selesai():
    tampilkan_tugas()
    if not daftar_tugas:
        return
    try:
        nomor = int(input("Masukkan nomor tugas yang selesai: "))
        if nomor < 1 or nomor > len(daftar_tugas):
            print("Validasi Gagal: Nomor tugas tidak ada!")
        else:
            status_selesai[nomor - 1] = True
            print("Tugas ditandai selesai!")
    except ValueError:
        print("Error: Input harus berupa angka!")

# === Mini Natalogi: Fitur Tambahan - Hapus & Edit ===
def hapus_tugas():
    tampilkan_tugas()
    if not daftar_tugas:
        return
    try:
        nomor = int(input("Masukkan nomor tugas yang dihapus: "))
        if nomor < 1 or nomor > len(daftar_tugas):
            print("Validasi Gagal: Nomor tugas tidak ada!")
        else:
            daftar_tugas.pop(nomor - 1)
            status_selesai.pop(nomor - 1)
            print("Tugas berhasil dihapus!")
    except ValueError:
        print("Error: Input harus berupa angka!")

def edit_tugas():
    tampilkan_tugas()
    if not daftar_tugas:
        return
    try:
        nomor = int(input("Masukkan nomor tugas yang diedit: "))
        if nomor < 1 or nomor > len(daftar_tugas):
            print("Validasi Gagal: Nomor tugas tidak ada!")
        else:
            judul_baru = input("Masukkan judul baru: ")
            if not validasi_judul(judul_baru):
                return
            daftar_tugas[nomor - 1] = judul_baru
            print("Tugas berhasil diedit!")
    except ValueError:
        print("Error: Input harus berupa angka!")

# === MENU UTAMA ===
while True:
    print("\n=== APLIKASI DAFTAR TUGAS ===")
    print("1. Tambah Tugas")
    print("2. Tampilkan Tugas")
    print("3. Tandai Selesai")
    print("4. Hapus Tugas")
    print("5. Edit Tugas")
    print("6. Keluar")
    pilihan = input("Pilih: ")

    if pilihan == "1":
        tambah_tugas()
    elif pilihan == "2":
        tampilkan_tugas()
    elif pilihan == "3":
        tandai_selesai()
    elif pilihan == "4":
        hapus_tugas()
    elif pilihan == "5":
        edit_tugas()
    elif pilihan == "6":
        print("Terima kasih!")
        break
    else:
        print("Pilihan tidak valid!")
