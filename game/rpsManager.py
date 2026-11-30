# // FUNGSI FILE INI: "OTAK" game Suit / Rock Paper Scissors (nggak ada tampilan GUI).
# // Aturan koin: Menang +2 koin, Kalah -1 koin, Seri 0 koin.

import random

PILIHAN_SUIT = ["Batu ✊", "Gunting ✌️", "Kertas ✋"]


class RpsManager:

    def __init__(self, koin_awal=5):
        # // ENCAPSULATION: Data private (__), diakses lewat getter.
        self.__skor = 0
        self.__ronde = 0
        self.__koin = koin_awal

    # // METHOD: Wajib punya minimal 1 koin buat main suit.
    def can_play(self):
        return self.__koin >= 1

    # // METHOD: Jalanin 1 ronde suit, atur koin (+2 / -1 / 0), balikin (hasil, pilihan_bot).
    def main(self, pilihan_user):
        if not self.can_play():
            return "habis", None

        self.__ronde = self.__ronde + 1
        pilihan_bot = random.choice(PILIHAN_SUIT)

        if pilihan_user == pilihan_bot:
            hasil = "seri"
        elif (
            (pilihan_user == "Batu ✊" and pilihan_bot == "Gunting ✌️")
            or (pilihan_user == "Gunting ✌️" and pilihan_bot == "Kertas ✋")
            or (pilihan_user == "Kertas ✋" and pilihan_bot == "Batu ✊")
        ):
            hasil = "menang"
            self.__skor = self.__skor + 1
            self.__koin = self.__koin + 2
        else:
            hasil = "kalah"
            self.__koin = max(0, self.__koin - 1)

        return hasil, pilihan_bot

    def get_score(self):
        return self.__skor

    def get_round(self):
        return self.__ronde

    def get_coins(self):
        return self.__koin
