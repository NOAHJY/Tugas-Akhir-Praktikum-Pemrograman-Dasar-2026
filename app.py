# =============================================================================
# FILE: app.py
# PERAN: "KOORDINATOR / MANAJER" — nyambungin semua bagian program.
# =============================================================================
#
# // File ini adalah "jembatan" antara semua layar:
# //   PetView <----> app.py <----> QuizView
# //                           <----> RpsView
#
# // QuizView & RpsView NGGAK perlu tau soal PetView, dan sebaliknya.
# // Mereka cukup "nitip" fungsi ke app.py buat dikerjain pas selesai.
# // Pola ini disebut CALLBACK — salah satu pola pemrograman paling penting!
#
# // ================================================================
# // CARA UBAH:
# //   - Ganti nama/jenis pet → edit baris __init__(nama_pet=..., jenis_pet=...)
# //   - Tambah layar baru   → copy pola buka_quiz() + selesai_quiz()
# //                           lalu tambah pilihan di dropdown petView.py
# // ================================================================
#
# =============================================================================


import tkinter as tk

# // IMPORT: Pinjam cetakan dari file-file lain di folder ini.
# // Kita pakai Cat sebagai default, tapi bisa diganti Dog dari pet.py.
from pet.pet import Cat
from pet.petView import PetView
from quiz.quizView import QuizView
from game.rpsView import RpsView


# =============================================================================
# CLASS: TamagotchiApp
# =============================================================================
# // CLASS = Cetakan untuk membuat aplikasi Tamagotchi.
# // Dari cetakan ini kita bisa buat 1 objek game di main.py.
#
class TamagotchiApp:

    # -------------------------------------------------------------------------
    # CONSTRUCTOR: __init__
    # -------------------------------------------------------------------------
    # // __init__ otomatis jalan pas object TamagotchiApp pertama kali dibuat.
    # // Tugasnya:
    # //   1. Bikin jendela utama (root)
    # //   2. Bikin objek Pet (si hewan peliharaan)
    # //   3. Bikin layar awal (PetView) dan langsung tampilkan
    #
    # // PARAMETER:
    # //   nama_pet  = nama si hewan, default "Mochi"
    # //   jenis_pet = class-nya (Cat atau Dog), default Cat
    # //               Ganti ke Dog kalau mau anjing: TamagotchiApp(jenis_pet=Dog)
    #
    def __init__(self, nama_pet="Mochi", jenis_pet=Cat):

        # // BUAT JENDELA UTAMA: tk.Tk() = bikin jendela kosong buat aplikasi GUI.
        self.root = tk.Tk()
        self.root.title("Tamagotchi Ngoding")
        self.root.geometry("560x680")        # ukuran awal jendela (lebar x tinggi)
        self.root.minsize(440, 560)          # ukuran minimum (biar nggak terlalu kecil)
        self.root.resizable(True, True)      # boleh digeser ukurannya
        self.root.configure(bg="#0f172a")    # warna latar jendela (dark navy)

        # // BUAT OBJECT PET: 'jenis_pet(nama_pet)' = cetak kucing/anjing baru!
        # // Kalau jenis_pet=Cat & nama_pet="Mochi" → ini bikin kucing bernama Mochi.
        # // INHERITANCE bekerja di sini: Cat/Dog adalah anak dari Pet di pet.py.
        self.pet = jenis_pet(nama_pet)

        # // BUAT LAYAR PET: Pasang tampilan pet ke jendela.
        # // Perhatikan: kita "titip" fungsi buka_quiz & buka_rps (TANPA tanda kurung!).
        # // Ini yang disebut CALLBACK — PetView nggak tau soal Quiz,
        # // dia cuma simpan referensi fungsi & panggil pas user klik.
        self.layar_pet = PetView(
            self.root,          # jendela utamanya
            self.pet,           # objek petnya
            self.buka_quiz,     # fungsi yang dipanggil kalau user mau belajar
            self.buka_rps,      # fungsi yang dipanggil kalau user mau main suit
        )

        # // Tampilkan layar pet di awal.
        self.layar_pet.tampil()

    # -------------------------------------------------------------------------
    # METHOD: buka_quiz
    # -------------------------------------------------------------------------
    # // Dipanggil oleh PetView saat user memilih "Belajar & Quiz" dari dropdown.
    # // Tugasnya: sembunyikan layar pet → buat & tampilkan layar quiz.
    #
    # // CALLBACK PATTERN:
    # //   Kita titipkan 'self.selesai_quiz' ke QuizView.
    # //   Nanti setelah quiz kelar, QuizView akan panggil selesai_quiz(xp, skor, total).
    # //   QuizView nggak perlu tau ada PetView — itu urusan app.py!
    #
    def buka_quiz(self):
        self.layar_pet.sembunyi()
        # // Buat object QuizView langsung di root yang sama (nggak buka jendela baru).
        # // 'saat_selesai' adalah slot fungsi yang QuizView panggil pas beres.
        QuizView(self.root, saat_selesai=self.selesai_quiz)

    # -------------------------------------------------------------------------
    # METHOD: buka_rps
    # -------------------------------------------------------------------------
    # // Dipanggil oleh PetView saat user memilih "Suit" dari dropdown.
    # // Meneruskan jumlah koin pet saat ini ke RpsView biar bisa dilanjutkan.
    #
    def buka_rps(self):
        self.layar_pet.sembunyi()
        # // koin_awal dikirim dari pet biar koin RPS nyambung sama koin pet.
        RpsView(self.root, saat_selesai=self.selesai_rps, koin_awal=self.pet.get_coins())

    # -------------------------------------------------------------------------
    # METHOD: selesai_quiz
    # -------------------------------------------------------------------------
    # // Ini adalah fungsi CALLBACK yang dititipkan ke QuizView.
    # // Dipanggil otomatis oleh QuizView saat user selesai semua soal.
    #
    # // PARAMETER YANG DITERIMA DARI QUIZVIEW:
    # //   xp    = total XP yang diraih (skor x XP_PER_BENAR)
    # //   skor  = jumlah jawaban benar
    # //   total = jumlah total soal
    #
    def selesai_quiz(self, xp, skor, total):
        # // Tampilkan kembali layar pet.
        self.layar_pet.tampil()
        # // Berikan hadiah XP ke pet dan tambah koin (1 koin per jawaban benar).
        # // koin_bonus=skor artinya 1 jawaban benar = 1 koin tambahan.
        self.layar_pet.kasih_hadiah(xp, skor, total, koin_bonus=skor)

    # -------------------------------------------------------------------------
    # METHOD: selesai_rps
    # -------------------------------------------------------------------------
    # // Ini adalah fungsi CALLBACK yang dititipkan ke RpsView.
    # // Dipanggil otomatis oleh RpsView saat user klik "Selesai".
    #
    # // PARAMETER YANG DITERIMA DARI RPSVIEW:
    # //   xp         = total XP dari kemenangan (skor x XP_PER_MENANG)
    # //   skor       = jumlah ronde yang menang
    # //   ronde      = jumlah total ronde yang dimainkan
    # //   koin_akhir = sisa koin setelah main RPS
    #
    def selesai_rps(self, xp, skor, ronde, koin_akhir):
        # // Simpan koin akhir dari RPS balik ke objek pet (via SETTER).
        self.pet.set_coins(koin_akhir)
        # // Tampilkan kembali layar pet.
        self.layar_pet.tampil()
        # // Berikan hadiah XP (tapi koin TIDAK ditambah lagi — sudah diatur di RpsManager).
        self.layar_pet.kasih_hadiah(xp, skor, ronde)

    # -------------------------------------------------------------------------
    # METHOD: run
    # -------------------------------------------------------------------------
    # // Nyalakan GUI loop — aplikasi terus hidup & respons klik user.
    # // Fungsi ini TIDAK akan selesai sampai user tutup jendela.
    #
    def run(self):
        # // mainloop() = "jaga terus jendela, respons semua event (klik, ketik, resize)."
        self.root.mainloop()


# =============================================================================
# FUNGSI ALTERNATIF: mulai_game
# =============================================================================
# // Kalau mau start game tanpa bikin object dulu, bisa pakai fungsi ini.
# // Contoh: mulai_game(nama_pet="Buddy", jenis_pet=Dog)
#
def mulai_game(nama_pet="Mochi", jenis_pet=Cat):
    app = TamagotchiApp(nama_pet=nama_pet, jenis_pet=jenis_pet)
    app.run()
