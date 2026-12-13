"""
Bagian 03 - Dictionary (pasangan key-value)
Program Kamus Istilah Matematika

Key   : istilah matematika (huruf kecil)
Value : arti / definisi istilah tersebut

Operasi: tampilkan semua, cari, tambah, ubah, hapus.
"""

kamus = {
    "bilangan prima": "Bilangan asli lebih dari 1 yang hanya memiliki dua faktor, yaitu 1 dan bilangan itu sendiri.",
    "pecahan": "Bilangan yang dinyatakan dalam bentuk a/b dengan b tidak sama dengan 0.",
    "median": "Nilai tengah dari sekumpulan data yang telah diurutkan.",
    "modus": "Nilai yang paling sering muncul dalam sekumpulan data.",
    "keliling": "Panjang seluruh sisi yang membatasi suatu bangun datar.",
    "luas": "Ukuran besarnya daerah yang dibatasi oleh sisi-sisi bangun datar.",
}


def normalisasi(istilah):
    """Key disimpan dalam huruf kecil tanpa spasi berlebih agar pencarian konsisten."""
    return " ".join(istilah.lower().split())


def tampilkan_semua(data):
    print("\n" + "=" * 70)
    print(f" DAFTAR ISTILAH MATEMATIKA ({len(data)} istilah)")
    print("=" * 70)
    if len(data) == 0:
        print(" (kamus kosong)")
    nomor = 1
    for istilah, arti in sorted(data.items()):
        print(f" {nomor:>2}. {istilah.title():<16}: {arti}")
        nomor += 1
    print("=" * 70)


def cari(data, istilah):
    """Mengembalikan arti istilah, atau None jika tidak ada."""
    return data.get(normalisasi(istilah))


def saran(data, istilah):
    """Daftar key yang mengandung potongan kata yang dicari."""
    kunci = normalisasi(istilah)
    return [k for k in data.keys() if kunci in k]


def tambah(data, istilah, arti):
    """Menambah istilah baru. Gagal jika istilah sudah ada atau isian kosong."""
    kunci = normalisasi(istilah)
    if kunci == "" or arti.strip() == "":
        return False, "Istilah dan arti tidak boleh kosong."
    if kunci in data:
        return False, f"Istilah '{kunci}' sudah ada. Gunakan menu ubah."
    data[kunci] = arti.strip()
    return True, f"Istilah '{kunci}' berhasil ditambahkan."


def ubah(data, istilah, arti_baru):
    kunci = normalisasi(istilah)
    if kunci not in data:
        return False, f"Istilah '{kunci}' tidak ditemukan."
    if arti_baru.strip() == "":
        return False, "Arti baru tidak boleh kosong."
    data[kunci] = arti_baru.strip()
    return True, f"Arti istilah '{kunci}' berhasil diubah."


def hapus(data, istilah):
    kunci = normalisasi(istilah)
    if kunci not in data:
        return False, f"Istilah '{kunci}' tidak ditemukan."
    del data[kunci]
    return True, f"Istilah '{kunci}' berhasil dihapus."


def menu():
    print("\nMENU KAMUS MATEMATIKA")
    print(" 1. Tampilkan semua istilah")
    print(" 2. Cari istilah")
    print(" 3. Tambah istilah")
    print(" 4. Ubah arti istilah")
    print(" 5. Hapus istilah")
    print(" 0. Keluar")


def main():
    while True:
        menu()
        pilihan = input("Pilih menu (0-5): ").strip()

        if pilihan == "1":
            tampilkan_semua(kamus)

        elif pilihan == "2":
            istilah = input("Istilah yang dicari: ")
            arti = cari(kamus, istilah)
            if arti is not None:
                print(f"-> {normalisasi(istilah).title()}: {arti}")
            else:
                print(f"-> Istilah '{normalisasi(istilah)}' tidak ada di kamus.")
                mirip = saran(kamus, istilah)
                if mirip:
                    print(f"   Mungkin maksud Anda: {', '.join(mirip)}")

        elif pilihan == "3":
            istilah = input("Istilah baru : ")
            arti = input("Artinya      : ")
            _, pesan = tambah(kamus, istilah, arti)
            print("->", pesan)

        elif pilihan == "4":
            istilah = input("Istilah yang diubah: ")
            arti = input("Arti baru          : ")
            _, pesan = ubah(kamus, istilah, arti)
            print("->", pesan)

        elif pilihan == "5":
            istilah = input("Istilah yang dihapus: ")
            _, pesan = hapus(kamus, istilah)
            print("->", pesan)

        elif pilihan == "0":
            print("Terima kasih, sampai jumpa!")
            break

        else:
            print("-> Pilihan tidak dikenal. Masukkan angka 0 sampai 5.")


if __name__ == "__main__":
    main()
