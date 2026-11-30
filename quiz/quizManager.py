# // FUNGSI FILE INI: Ini adalah "OTAK" pelajaran & quiz (ngatur antrian, cek jawaban, hitung skor).
# // Di file ini NGGAK ADA tampilan jendela sama sekali. Logika dipisah dari UI!

from quiz.questions import QUESTIONS


# // CLASS: Cetakan buat satu sesi belajar + quiz (ala Brilliant.org).
class QuizManager:

    # // CONSTRUCTOR: Nyiapin antrian materi dari langkah 1 sampai akhir secara berurutan.
    def __init__(self):

        # // ENCAPSULATION: Data private (__), cuma class ini yang boleh ngubah langsung.
        # // QUEUE (ANTRIAN FIFO): First In, First Out.
        # // Langkah 1 masuk antrian duluan -> bakal keluar & dipelajari duluan!
        self.__antrian = []
        self.__skor = 0
        self.__total = len(QUESTIONS)
        self.__nomor_sekarang = 0

        for langkah in QUESTIONS:
            self.enqueue(langkah)

    # // OPERASI QUEUE "enqueue": Masukin langkah belajar ke barisan PALING BELAKANG.
    def enqueue(self, langkah):
        self.__antrian.append(langkah)

    # // OPERASI QUEUE "dequeue": Ambil langkah belajar dari barisan PALING DEPAN.
    def dequeue(self):
        self.__nomor_sekarang = self.__nomor_sekarang + 1
        return self.__antrian.pop(0)

    # // METHOD: Ngecek masih ada langkah yang ngantri nggak? (True / False)
    def has_next(self):
        return len(self.__antrian) > 0

    # // METHOD: Ngecek pilihan user bener atau salah. Kalau bener, skor nambah 1.
    def check_answer(self, langkah, pilihan_user):
        bener = (pilihan_user == langkah["jawaban"])
        if bener:
            self.__skor = self.__skor + 1
        return bener

    # // GETTER: Buat file tampilan (UI) baca skor & nomor langkah tanpa bisa ngubah isinya.
    def get_score(self):
        return self.__skor

    def get_total(self):
        return self.__total

    def get_current_number(self):
        return self.__nomor_sekarang
