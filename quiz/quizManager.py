# =============================================================================
# FILE: quiz/quizManager.py
# PERAN: "OTAK" quiz — ngatur antrian soal, cek jawaban, hitung skor.
# =============================================================================
#
# // File ini NGGAK ada tampilan GUI. Hanya logika murni.
# // Pemisahan ini memudahkan maintenance:
# //   - Mau ganti soal?     → edit questions.py
# //   - Mau ganti tampilan? → edit quizView.py
# //   - Mau ganti aturan skor? → edit file ini
#
# // KONSEP UTAMA YANG DITUNJUKKAN:
# //   ✅ QUEUE (Antrian FIFO — First In, First Out)
# //   ✅ ENCAPSULATION (data dikunci dengan __)
# //   ✅ GETTER (baca data lewat method resmi)
#
# // ================================================================
# // CARA GANTI SUMBER SOAL:
# //   Ubah baris import di bawah:
# //     from quiz.questions import QUESTIONS
# //   Ganti QUESTIONS dengan list lain yang formatnya sama
# //   (tiap item punya kunci: topik, materi, soal, pilihan, jawaban, jelasin)
# // ================================================================
#
# =============================================================================


# // Import daftar soal dari file questions.py.
from quiz.questions import QUESTIONS


# =============================================================================
# CLASS: QuizManager
# =============================================================================
# // Cetakan untuk satu sesi quiz. Tiap kali user buka layar quiz,
# // object baru dibuat → antrian diisi ulang dari awal.
#
class QuizManager:

    # -------------------------------------------------------------------------
    # CONSTRUCTOR: __init__
    # -------------------------------------------------------------------------
    # // Nyiapin antrian soal dari langkah 1 sampai terakhir secara berurutan.
    #
    def __init__(self):

        # // ================================================================
        # // ENCAPSULATION: Semua data pakai __ (private).
        # // Hanya bisa dibaca lewat GETTER di bawah, bukan langsung dari luar.
        # // ================================================================

        # // QUEUE (ANTRIAN FIFO): Bayangin antrian kantin sekolah.
        # //   Yang pertama masuk antrian = yang pertama dilayani!
        # //   Di Python, kita pakai list biasa: append() = masuk dari belakang,
        # //   pop(0) = keluar dari depan.
        self.__antrian          = []
        self.__skor             = 0
        self.__total            = len(QUESTIONS)   # hitung berapa soal totalnya
        self.__nomor_sekarang   = 0                # penghitung soal yang sudah diambil

        # // MENGISI ANTRIAN: Semua soal dari QUESTIONS dimasukkan ke antrian.
        # // Urutan masuk = urutan di QUESTIONS (1, 2, 3, ... 8).
        for langkah in QUESTIONS:
            self.enqueue(langkah)

    # =========================================================================
    # OPERASI QUEUE: enqueue & dequeue
    # =========================================================================

    # // ENQUEUE: Masukin item ke barisan PALING BELAKANG.
    # // Analoginya: "ngantri di belakang."
    # // list.append() = tambahkan ke ujung kanan list.
    def enqueue(self, langkah):
        self.__antrian.append(langkah)

    # // DEQUEUE: Ambil item dari barisan PALING DEPAN (yang paling lama ngantri).
    # // Analoginya: "dilayani & keluar dari antrian."
    # // list.pop(0) = ambil & hapus elemen pertama (paling depan).
    def dequeue(self):
        self.__nomor_sekarang = self.__nomor_sekarang + 1   # hitung soal yang sudah diambil
        return self.__antrian.pop(0)                         # ambil & kembalikan soal pertama

    # =========================================================================
    # METHOD: has_next
    # =========================================================================
    # // Cek apakah masih ada soal yang ngantri.
    # // Return True kalau ada, False kalau antrian kosong.
    # // Dipakai quizView.py buat tahu kapan harus tampilkan tombol "Selesai".
    #
    def has_next(self):
        return len(self.__antrian) > 0

    # =========================================================================
    # METHOD: check_answer
    # =========================================================================
    # // Cek jawaban user. Kalau benar, tambah skor.
    # // Return True (benar) atau False (salah).
    #
    # // PARAMETER:
    # //   langkah       = satu soal (dictionary) yang sedang dijawab
    # //   pilihan_user  = nomor pilihan yang dipilih user (0, 1, 2, atau 3)
    #
    def check_answer(self, langkah, pilihan_user):
        # // Bandingkan pilihan user dengan kunci jawaban di dictionary.
        bener = (pilihan_user == langkah["jawaban"])
        if bener:
            self.__skor = self.__skor + 1   # tambah skor kalau benar
        return bener

    # =========================================================================
    # GETTER: Baca data internal (skor, total, nomor sekarang)
    # =========================================================================
    # // Dipakai quizView.py buat nampilin progres & hasil akhir.
    # // Data tetap private (__), cuma bisa dibaca lewat getter ini.
    #
    def get_score(self):
        return self.__skor

    def get_total(self):
        return self.__total

    def get_current_number(self):
        return self.__nomor_sekarang
