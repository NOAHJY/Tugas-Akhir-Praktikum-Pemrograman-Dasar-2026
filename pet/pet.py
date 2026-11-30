# =============================================================================
# FILE: pet/pet.py
# PERAN: "OTAK" si pet — aturan & data (NGGAK ada tampilan GUI di sini!)
# =============================================================================
#
# // File ini menampilkan hampir semua konsep OOP penting:
# //   ✅ CLASS & OBJECT (cetakan vs benda nyata)
# //   ✅ CONSTRUCTOR (__init__)
# //   ✅ ENCAPSULATION (data dikunci dengan __)
# //   ✅ GETTER (baca data terkunci)
# //   ✅ SETTER (ubah data terkunci dengan aman)
# //   ✅ INHERITANCE (anak mewarisi sifat induk)
# //   ✅ POLYMORPHISM (nama method sama, hasil beda tergantung jenis hewan)
#
# // ================================================================
# // CARA UBAH ATURAN NAIK LEVEL  → edit method xp_needed()
# // CARA UBAH KOIN AWAL          → ganti self.__coins = 5 di __init__
# // CARA UBAH KECEPATAN LAPAR    → edit LAPAR_TIAP_MS di petView.py
# // CARA TAMBAH HEWAN BARU       → lihat contoh class Cat & Dog di bawah
# //                                 copy salah satu, ganti get_kind(),
# //                                 get_emoji(), dan get_image_choices()
# // ================================================================
#
# =============================================================================


# =============================================================================
# CLASS: Pet  (INDUK / ORANG TUA)
# =============================================================================
# // CLASS = Cetakan. Kayak cetakan kue: belum jadi apa-apa sampai "dicetak".
# // Pet adalah induk dari semua hewan. Isinya aturan UMUM yang berlaku buat semua.
# //
# // Semua hewan (Cat, Dog, dsb) akan MEWARISI semua skill yang ada di sini
# // lewat mekanisme INHERITANCE tanpa perlu nulis ulang kodenya.
#
class Pet:

    # -------------------------------------------------------------------------
    # CONSTRUCTOR: __init__
    # -------------------------------------------------------------------------
    # // __init__ = "momen lahir" si pet. Jalan OTOMATIS saat object baru dibuat.
    # // Analoginya: pas bayi lahir, langsung punya nama, berat, & golongan darah.
    #
    # // PARAMETER:
    # //   self = "aku sendiri" — Python pakai ini biar data tiap pet nggak ketukar.
    # //          Kalau Mochi & Oyen dua-duanya kucing, 'self' yang bedain data mereka!
    # //   name = nama si pet (dikasih saat bikin object, contoh: Cat("Mochi"))
    #
    def __init__(self, name):

        # // ================================================================
        # // ENCAPSULATION (BUNGKUS DATA): Variabel dengan __ di depan = PRIVATE.
        # // Artinya: file lain NGGAK BISA baca/ubah langsung. Wajib lewat
        # // pintu resmi (GETTER untuk baca, SETTER untuk ubah).
        # //
        # // Kenapa dikunci? Biar angkanya aman! Tanpa enkapsulasi, kode nakal
        # // bisa nulis pet.__fullness = 9999 atau pet.__level = -100.
        # // Dengan SETTER, kita bisa pasang penjaga (if value < 0: value = 0).
        # // ================================================================

        self.__name     = name    # nama pet (teks)
        self.__fullness = 50      # kekenyangan awal: 50% (skala 0–100)
        self.__xp       = 0       # XP (pengalaman) awal: 0
        self.__level    = 1       # level awal: 1
        self.__coins    = 5       # koin awal buat main game Suit (RPS)

    # =========================================================================
    # GETTER: Baca data private dari luar class
    # =========================================================================
    # // GETTER = Pintu resmi buat MEMBACA data yang dikunci (__).
    # // Nggak ada logika rumit di sini, cuma 'return' nilai.
    # // File tampilan (petView.py) pakai getter ini buat nampilin info pet ke layar.
    #
    def get_name(self):
        return self.__name

    def get_fullness(self):
        return self.__fullness

    def get_xp(self):
        return self.__xp

    def get_level(self):
        return self.__level

    def get_coins(self):
        return self.__coins

    # =========================================================================
    # SETTER: Ubah data private dengan aman (ada validasi/penjaga)
    # =========================================================================
    # // SETTER = Pintu resmi buat MENGUBAH data yang dikunci (__).
    # // Bedanya sama getter: setter bisa nolak/koreksi nilai yang ngaco
    # // sebelum disimpan.
    #
    # // Contoh: set_fullness(150) → dikepas jadi 100. set_fullness(-5) → dikepas jadi 0.
    # // Ini VALIDASI: data terjaga selalu di antara batas yang masuk akal.
    #
    def set_fullness(self, value):
        # // Pastikan kekenyangan nggak pernah di bawah 0 (lapar banget)
        if value < 0:
            value = 0
        # // Pastikan kekenyangan nggak pernah di atas 100 (kenyang pol)
        if value > 100:
            value = 100
        self.__fullness = value

    def set_coins(self, value):
        # // Koin minimal 0 (nggak boleh minus)
        if value < 0:
            value = 0
        self.__coins = value

    # // METHOD BANTU: Tambah koin tanpa perlu tau nilai sekarang.
    # // Pemanggil cukup bilang "tambahin 2", set_coins yang urus sisanya.
    def add_coins(self, amount):
        self.set_coins(self.__coins + amount)

    # =========================================================================
    # METHOD: Logika & Aturan Pet
    # =========================================================================

    # // Ngitung berapa XP yang dibutuhkan untuk naik ke level berikutnya.
    # // Formula: level sekarang × 50. Level 1 butuh 50 XP, level 2 butuh 100 XP, dst.
    # // CARA UBAH: Ganti formula di sini kalau mau naik level lebih cepat/lambat.
    def xp_needed(self):
        return self.__level * 50

    # // Ngecek apakah pet lagi lapar (kekenyangan ≤ 40 = lapar, ≥ 41 = kenyang).
    # // Return True atau False. Dipakai di get_mood() & petView.py buat tampilan.
    def is_hungry(self):
        return self.__fullness <= 40

    # // Ngecek apakah pet SAKIT (kekenyangan menyentuh 0 = sakit).
    # // Pet sakit NGGAK BISA main quiz atau RPS sampai dikasih makan!
    # // CARA UBAH BATAS SAKIT: ganti == 0 jadi misalnya <= 10 buat lebih sensitif.
    def is_sick(self):
        return self.__fullness == 0

    # // METHOD KASIH MAKAN: Nambah kekenyangan 25 poin dan berikan 5 XP.
    # // Return True kalau gara-gara makan ini pet naik level, False kalau belum.
    # // 'return' di sini penting: petView.py pakai hasilnya buat munculin pop-up naik level!
    def feed(self):
        self.set_fullness(self.__fullness + 25)   # pakai SETTER biar aman (nggak melebihi 100)
        return self.gain_xp(5)                    # kasih 5 XP, return True/False naik level

    # // METHOD LAPAR: Kurangi kekenyangan sebanyak 'amount' poin.
    # // Dipanggil tiap 5 detik oleh timer di petView.py (detak_lapar).
    def get_hungrier(self, amount=5):
        self.set_fullness(self.__fullness - amount)   # pakai SETTER biar nggak minus

    # // METHOD NAIK LEVEL: Tambah XP, cek apakah cukup buat naik level.
    # // Pakai LOOP biar bisa naik beberapa level sekaligus (kalau XP-nya gede).
    # // Contoh: kalau dapet 200 XP dan butuh 50/langkah, bisa naik 4 level sekaligus!
    def gain_xp(self, amount):
        self.__xp = self.__xp + amount
        naik_level = False

        # // LOOP 'while': Terus ulang selama XP masih cukup buat naik level lagi.
        while self.__xp >= self.xp_needed():
            self.level_up()
            naik_level = True

        return naik_level   # True = naik level (buat munculin pop-up di petView.py)

    # // METHOD INTERNAL: Proses fisik naik level (kurangi XP, tambah level).
    # // Nggak perlu dipanggil dari luar — gain_xp() yang ngurus kapan ini dipanggil.
    def level_up(self):
        self.__xp    = self.__xp - self.xp_needed()   # bayar "biaya" XP naik level
        self.__level = self.__level + 1                # naikkan angka level

    # =========================================================================
    # METHOD yang akan di-OVERRIDE oleh anak class (POLYMORPHISM):
    # =========================================================================
    # // Method di bawah ini sengaja dibuat simpel/kosong di class Pet.
    # // Tiap anak class (Cat, Dog) WAJIB ngisi sendiri dengan versi mereka.
    # // Ini yang disebut POLYMORPHISM: nama method sama, tapi hasilnya beda
    # // tergantung jenis hewan yang dipanggil.
    #
    # // CARA CEKNYA:
    # //   kucing = Cat("Mochi")
    # //   anjing = Dog("Rex")
    # //   kucing.get_emoji()  → 🐱   (dari class Cat)
    # //   anjing.get_emoji()  → 🐶   (dari class Dog)
    # //   Nama method-nya sama: get_emoji() — tapi hasilnya beda. Itu POLYMORPHISM!

    def get_kind(self):
        return "pet"   # jenis generik, diisi ulang di anak class

    def get_emoji(self):
        return "🐾"    # emoji generik, diisi ulang di anak class

    # // get_mood() pakai is_sick() & is_hungry() buat nentuin kondisi pet.
    # // Hasilnya: "sakit" / "lapar" / "kenyang" — string ini dipakai di get_image_choices().
    def get_mood(self):
        if self.is_sick():
            return "sakit"
        if self.is_hungry():
            return "lapar"
        return "kenyang"

    # // get_image_choices() = daftar nama file gambar yang dicoba satu per satu.
    # // Di class Pet, daftarnya kosong → semua hewan WAJIB ngisi di anak class-nya.
    # //
    # // CARA KERJA: petView.py coba buka file pertama → kalau nggak ada, coba berikutnya
    # //             → kalau semua gagal, tampilkan emoji.
    def get_image_choices(self):
        return []   # wajib diisi ulang di tiap anak class


# =============================================================================
# CLASS: Cat  (ANAK dari Pet)
# =============================================================================
# // INHERITANCE (PEWARISAN): '(Pet)' berarti Cat adalah ANAK dari Pet.
# //
# // Cat mewarisi SEMUA method dari Pet:
# //   ✅ get_name(), get_fullness(), get_xp(), get_level(), get_coins()
# //   ✅ set_fullness(), set_coins(), add_coins()
# //   ✅ feed(), get_hungrier(), gain_xp(), is_hungry(), is_sick()
# //
# // Cat cuma perlu OVERRIDE method yang hasilnya BERBEDA untuk kucing:
# //   ✅ get_kind()          → "cat"
# //   ✅ get_emoji()         → "🐱"
# //   ✅ get_image_choices() → daftar nama file foto kucing
#
# // CARA TAMBAH HEWAN BARU:
# //   1. Copy semua baris class Cat(...) di bawah
# //   2. Ganti nama class (misal: class Rabbit(Pet))
# //   3. Isi get_kind(), get_emoji(), get_image_choices() sesuai hewan baru
# //   4. Tambahkan foto di folder assets/ sesuai format yang kamu tentukan
# //   5. Di app.py, ganti jenis_pet=Cat menjadi jenis_pet=Rabbit
#
class Cat(Pet):

    # // OVERRIDE get_kind(): Versi kucing dari method ini.
    def get_kind(self):
        return "cat"

    # // OVERRIDE get_emoji(): Kucing pakai emoji 🐱.
    def get_emoji(self):
        return "🐱"

    # // OVERRIDE get_image_choices(): Daftar nama file foto yang dicoba secara urut.
    # //
    # // CARA KERJA:
    # //   1. Coba foto spesifik level & mood: "cat_lv1_kenyang.png"  ← paling spesifik
    # //   2. Kalau nggak ada, coba foto mood umum: "cat_kenyang.png"
    # //   3. Kalau masih nggak ada, coba foto mood saja: "kenyang.png"
    # //   4. Kalau semua gagal, petView.py tampilkan emoji
    # //
    # // CARA UBAH FORMAT NAMA FILE:
    # //   Edit string di dalam list pilihan di bawah sesuai nama file di folder assets/.
    # //   Misal kalau nama filenya "kucing_lv1_senang.png", ubah format di sini.
    def get_image_choices(self):
        mood  = self.get_mood()    # "kenyang", "lapar", atau "sakit"
        level = self.get_level()   # angka level saat ini (1, 2, 3, ...)
        pilihan = [
            f"cat_lv{level}_{mood}.png",   # paling spesifik (level + kondisi)
            f"cat_{mood}.png",             # cukup spesifik (kondisi kucing)
            f"{mood}.png",                 # umum (kondisi saja)
        ]
        return pilihan


# =============================================================================
# CLASS: Dog  (ANAK dari Pet)
# =============================================================================
# // Sama persis konsepnya dengan Cat, tapi untuk anjing.
# // Dog juga mewarisi semua skill dari Pet via INHERITANCE.
#
class Dog(Pet):

    # // OVERRIDE get_kind(): Versi anjing.
    def get_kind(self):
        return "dog"

    # // OVERRIDE get_emoji(): Anjing pakai emoji 🐶.
    def get_emoji(self):
        return "🐶"

    # // OVERRIDE get_image_choices(): Format nama file foto anjing.
    # // CARA UBAH: Sama seperti di Cat, edit format string sesuai nama file di assets/.
    def get_image_choices(self):
        mood  = self.get_mood()
        level = self.get_level()
        return [
            f"dog_lv{level}_{mood}.png",   # spesifik (level + kondisi anjing)
            f"dog_{mood}.png",             # kondisi anjing umum
        ]
