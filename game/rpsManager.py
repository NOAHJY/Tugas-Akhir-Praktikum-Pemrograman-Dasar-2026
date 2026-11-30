# =============================================================================
# FILE: game/rpsManager.py
# PERAN: "OTAK" game Suit / Rock Paper Scissors — logika & aturan koin.
# =============================================================================
#
# // File ini NGGAK ada tampilan GUI. Hanya logika game murni.
# //
# // ATURAN KOIN:
# //   Menang → +2 koin   (reward buat yang bagus mainnya)
# //   Kalah  → -1 koin   (konsekuensi buat yang kalah)
# //   Seri   →  0 koin   (nggak ada yang untung atau rugi)
# //   Butuh minimal 1 koin buat bisa main (dicek lewat can_play())
#
# // KONSEP YANG DITUNJUKKAN:
# //   ✅ ENCAPSULATION (data dikunci dengan __)
# //   ✅ GETTER (baca data terkunci)
# //   ✅ RANDOM (komputer pilih secara acak)
#
# // ================================================================
# // CARA UBAH ATURAN KOIN:
# //   Cari blok if hasil == "menang" / "kalah" di method main() di bawah
# //   dan ganti angka koin yang ditambah/dikurangi.
# // CARA UBAH PILIHAN SUIT:
# //   Edit list PILIHAN_SUIT di bawah (dan sesuaikan logika menang/kalah di main()).
# // ================================================================
#
# =============================================================================


# // random dipakai buat bikin bot milih secara acak.
import random

# // Daftar 3 pilihan yang bisa dipilih user maupun bot.
# // Dipakai juga di rpsView.py untuk membuat tombol (di-import dari sini).
PILIHAN_SUIT = ["Batu ✊", "Gunting ✌️", "Kertas ✋"]


# =============================================================================
# CLASS: RpsManager
# =============================================================================
# // Cetakan untuk satu sesi game Suit.
# // Object baru dibuat oleh RpsView saat user masuk ke layar Suit.
#
class RpsManager:

    # -------------------------------------------------------------------------
    # CONSTRUCTOR: __init__
    # -------------------------------------------------------------------------
    # // Nyiapin data sesi game: skor, jumlah ronde, dan koin awal.
    #
    # // PARAMETER:
    # //   koin_awal = koin yang dibawa dari pet saat ini (dikirim dari app.py)
    #
    def __init__(self, koin_awal=5):

        # // ENCAPSULATION: Semua data pakai __ (private).
        # // Hanya bisa dibaca lewat GETTER di bawah.
        self.__skor  = 0           # jumlah ronde yang dimenangkan
        self.__ronde = 0           # jumlah total ronde yang dimainkan
        self.__koin  = koin_awal   # koin saat ini (berubah tiap ronde)

    # =========================================================================
    # METHOD: can_play  (GERBANG / GATE)
    # =========================================================================
    # // Cek apakah user boleh main ronde berikutnya.
    # // Butuh MINIMAL 1 koin — biar ada "taruhan" yang bermakna.
    # // Return True (boleh main) atau False (koin habis).
    # // Dipanggil oleh rpsView.py sebelum user boleh klik tombol suit.
    #
    def can_play(self):
        return self.__koin >= 1

    # =========================================================================
    # METHOD: main  (Jalankan 1 ronde Suit)
    # =========================================================================
    # // Proses 1 ronde: bot pilih acak, tentukan pemenang, update koin.
    # // Return: (hasil, pilihan_bot)
    # //   hasil       = "menang" / "kalah" / "seri" / "habis"
    # //   pilihan_bot = string pilihan bot (atau None kalau koin habis)
    #
    def main(self, pilihan_user):
        # // Cek koin dulu sebelum lanjut.
        if not self.can_play():
            return "habis", None   # koin habis → tolak ronde

        self.__ronde = self.__ronde + 1

        # // BOT PILIH ACAK: random.choice(list) = ambil 1 elemen secara acak dari list.
        # // Karena acak, nggak ada yang bisa curang atau tahu pilihan bot duluan!
        pilihan_bot = random.choice(PILIHAN_SUIT)

        # // TENTUKAN PEMENANG dengan logika suit standar:
        if pilihan_user == pilihan_bot:
            # // SERI: Pilihan sama persis.
            hasil = "seri"
            # // Koin: 0 (nggak ada perubahan)

        elif (
            (pilihan_user == "Batu ✊"    and pilihan_bot == "Gunting ✌️") or
            (pilihan_user == "Gunting ✌️" and pilihan_bot == "Kertas ✋")  or
            (pilihan_user == "Kertas ✋"  and pilihan_bot == "Batu ✊")
        ):
            # // MENANG: Pilihan user mengalahkan pilihan bot.
            hasil         = "menang"
            self.__skor   = self.__skor + 1          # tambah skor menang
            self.__koin   = self.__koin + 2          # REWARD: +2 koin

        else:
            # // KALAH: Semua kondisi selain seri dan menang = kalah.
            hasil         = "kalah"
            self.__koin   = max(0, self.__koin - 1)  # PENALTI: -1 koin (minimal 0)

        return hasil, pilihan_bot

    # =========================================================================
    # GETTER: Baca data sesi game dari luar class
    # =========================================================================
    # // rpsView.py pakai getter ini buat nampilin skor, ronde, dan koin ke layar.

    def get_score(self):
        return self.__skor

    def get_round(self):
        return self.__ronde

    def get_coins(self):
        return self.__koin
