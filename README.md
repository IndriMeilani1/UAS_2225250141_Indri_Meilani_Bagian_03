# Bagian 03 — Dictionary (Struktur Pasangan Key-Value)

## Kamus Istilah Matematika

File program: [`kamus_matematika.py`](kamus_matematika.py)

### Tujuan Program
Program ini adalah **kamus istilah matematika** sederhana berbasis menu. Data disimpan dalam **dictionary**:

- **key** = istilah matematika (disimpan huruf kecil), contoh `"median"`
- **value** = arti/definisi istilah, contoh `"Nilai tengah dari sekumpulan data yang telah diurutkan."`

Pengguna dapat menampilkan seluruh isi kamus, mencari, menambah, mengubah, dan menghapus istilah.

### Cara Menjalankan
```bash
python kamus_matematika.py
```

### Pemenuhan Ketentuan Soal
| Ketentuan | Implementasi |
|---|---|
| Dictionary minimal 5 pasangan key-value | `kamus` berisi 6 istilah awal: bilangan prima, pecahan, median, modus, keliling, luas |
| Menambah data | `tambah()` → `data[kunci] = arti` (ditolak bila key sudah ada) |
| Mengubah data | `ubah()` → `data[kunci] = arti_baru` (hanya bila key ada) |
| Menghapus data | `hapus()` → `del data[kunci]` |
| Mencari data berdasarkan key | `cari()` → `data.get(kunci)`; bila tidak ada, `saran()` memberi key yang mirip |
| Menampilkan isi dengan perulangan | `tampilkan_semua()` → `for istilah, arti in sorted(data.items()):` |

### Langkah-langkah Algoritma
1. **Mulai.** Buat dictionary `kamus` berisi 6 pasangan istilah–arti.
2. **Ulangi** (perulangan `while True`):
   1. Tampilkan menu 0–5 dan baca pilihan pengguna.
   2. **Pilihan 1 – Tampilkan:** untuk setiap pasangan `(istilah, arti)` dalam `sorted(kamus.items())`, cetak nomor, istilah (huruf awal kapital dengan `title()`), dan arti.
   3. **Pilihan 2 – Cari:** normalisasi masukan (huruf kecil, spasi rapi) → `kamus.get(kunci)`.
      - Jika ditemukan → tampilkan artinya.
      - Jika tidak → tampilkan pesan, lalu cari key yang *mengandung* kata tersebut sebagai saran.
   4. **Pilihan 3 – Tambah:** baca istilah dan arti. Jika kosong → tolak. Jika key sudah ada → tolak (sarankan menu ubah). Selain itu → `kamus[kunci] = arti`.
   5. **Pilihan 4 – Ubah:** jika key ada dan arti baru tidak kosong → `kamus[kunci] = arti_baru`; jika tidak → pesan kesalahan.
   6. **Pilihan 5 – Hapus:** jika key ada → `del kamus[kunci]`; jika tidak → pesan "tidak ditemukan".
   7. **Pilihan 0:** cetak salam penutup, keluar dari perulangan.
   8. **Pilihan lain:** tampilkan pesan "pilihan tidak dikenal".
3. **Selesai.**

Normalisasi key (`" ".join(istilah.lower().split())`) membuat pencarian tidak peka huruf besar/kecil: `MEDIAN`, `Median`, dan `median` dianggap sama.

### Contoh Masukan
Urutan masukan pengguna dalam satu sesi:
```
1                         -> tampilkan semua
2, MEDIAN                 -> cari "MEDIAN"
2, prima                  -> cari "prima" (tidak ada, muncul saran)
3, Mean, Rata-rata dari sekumpulan data, yaitu jumlah data dibagi banyak data.
3, median, x              -> tambah istilah yang sudah ada (ditolak)
4, luas, Ukuran daerah di dalam batas bangun datar, dinyatakan dalam satuan persegi.
5, modus                  -> hapus
5, volume                 -> hapus istilah yang tidak ada
9                         -> pilihan tidak valid
1                         -> tampilkan semua lagi
0                         -> keluar
```

### Contoh Keluaran (diringkas, menu tidak ditulis berulang)
```
Pilih menu (0-5): 1
======================================================================
 DAFTAR ISTILAH MATEMATIKA (6 istilah)
======================================================================
  1. Bilangan Prima  : Bilangan asli lebih dari 1 yang hanya memiliki dua faktor, yaitu 1 dan bilangan itu sendiri.
  2. Keliling        : Panjang seluruh sisi yang membatasi suatu bangun datar.
  3. Luas            : Ukuran besarnya daerah yang dibatasi oleh sisi-sisi bangun datar.
  4. Median          : Nilai tengah dari sekumpulan data yang telah diurutkan.
  5. Modus           : Nilai yang paling sering muncul dalam sekumpulan data.
  6. Pecahan         : Bilangan yang dinyatakan dalam bentuk a/b dengan b tidak sama dengan 0.
======================================================================

Pilih menu (0-5): 2
Istilah yang dicari: MEDIAN
-> Median: Nilai tengah dari sekumpulan data yang telah diurutkan.

Pilih menu (0-5): 2
Istilah yang dicari: prima
-> Istilah 'prima' tidak ada di kamus.
   Mungkin maksud Anda: bilangan prima

Pilih menu (0-5): 3
Istilah baru : Mean
Artinya      : Rata-rata dari sekumpulan data, yaitu jumlah data dibagi banyak data.
-> Istilah 'mean' berhasil ditambahkan.

Pilih menu (0-5): 3
Istilah baru : median
Artinya      : x
-> Istilah 'median' sudah ada. Gunakan menu ubah.

Pilih menu (0-5): 4
Istilah yang diubah: luas
Arti baru          : Ukuran daerah di dalam batas bangun datar, dinyatakan dalam satuan persegi.
-> Arti istilah 'luas' berhasil diubah.

Pilih menu (0-5): 5
Istilah yang dihapus: modus
-> Istilah 'modus' berhasil dihapus.

Pilih menu (0-5): 5
Istilah yang dihapus: volume
-> Istilah 'volume' tidak ditemukan.

Pilih menu (0-5): 9
-> Pilihan tidak dikenal. Masukkan angka 0 sampai 5.

Pilih menu (0-5): 1
======================================================================
 DAFTAR ISTILAH MATEMATIKA (6 istilah)
======================================================================
  1. Bilangan Prima  : Bilangan asli lebih dari 1 yang hanya memiliki dua faktor, yaitu 1 dan bilangan itu sendiri.
  2. Keliling        : Panjang seluruh sisi yang membatasi suatu bangun datar.
  3. Luas            : Ukuran daerah di dalam batas bangun datar, dinyatakan dalam satuan persegi.
  4. Mean            : Rata-rata dari sekumpulan data, yaitu jumlah data dibagi banyak data.
  5. Median          : Nilai tengah dari sekumpulan data yang telah diurutkan.
  6. Pecahan         : Bilangan yang dinyatakan dalam bentuk a/b dengan b tidak sama dengan 0.
======================================================================

Pilih menu (0-5): 0
Terima kasih, sampai jumpa!
```
Terlihat hasil akhir: **Mean** bertambah, arti **Luas** berubah, dan **Modus** terhapus.
