# =============================================================================
# FILE: main.py
# PERAN: "TOMBOL START" — pintu masuk utama program ini.
# =============================================================================
#
# // Bayangin program ini kayak restoran:
# //   - main.py     = pintu masuknya (tempat kamu masuk)
# //   - app.py      = manajer restoran (ngatur semua meja & pelayan)
# //   - pet.py      = aturan soal si pet (data & logika)
# //   - petView.py  = tampilan meja si pet (yang kamu lihat)
# //   - dst.
#
# // File ini SENGAJA dibuat super singkat.
# // Semua pengaturan ada di app.py. Main.py cuma bilang: "MULAI!"
#
# // CARA JALANIN PROGRAM:
# //   python3 main.py
#
# // CARA UBAH NAMA ATAU JENIS PET:
# //   Buka app.py, cari baris TamagotchiApp(nama_pet=..., jenis_pet=...)
#
# =============================================================================


# // IMPORT: Pinjam cetakan TamagotchiApp dari file app.py.
# // 'from ... import ...' artinya ambil 1 benda spesifik dari file lain.
from app import TamagotchiApp


# // KONDISI KHUSUS PYTHON: Baris ini artinya
# //   "Jalankan kode di bawah HANYA kalau file ini yang langsung di-run."
# //   Kalau file ini di-import oleh file lain, kode di bawah TIDAK jalan.
# //   Ini standar Python untuk mencegah program nyala nggak sengaja.
if __name__ == "__main__":

    # // BUAT OBJECT: Ini kayak "nyalain mesin" dengan cetakan TamagotchiApp.
    # // Setelah baris ini, semua jendela, tombol, dan pet sudah siap!
    game = TamagotchiApp()

    # // JALANKAN LOOP GUI: Aplikasi terus hidup & nunggu klik user sampai jendela ditutup.
    game.run()
