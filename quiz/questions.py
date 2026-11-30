# // FUNGSI FILE INI: Isi pelajaran & tebak-tebakan seru buat anak-anak belajar ngoding!
# // Nggak ada logika dan nggak ada tampilan di sini, cuma daftar cerita & soal.

QUESTIONS = [
    {
        "topik": "1. Pinjam Alat (import)",
        "materi": (
            "Bayangin kamu mau menggambar, tapi nggak punya pensil warna.\n"
            "Daripada bikin pensil sendiri, tinggal PINJAM punya teman!\n"
            "Di Python, cara pinjam kode dari file lain pakai kata 'import'.\n\n"
            "Contoh:\n"
            "  import tkinter as tk       # pinjam alat pembuat layar\n"
            "  from pet.pet import Cat    # pinjam cetakan Kucing dari file pet.py"
        ),
        "soal": "Kalau kita mau pinjam kode 'Dog' dari file pet/pet.py, pakai kata apa?",
        "pilihan": [
            "from pet.pet import Dog",
            "buat Dog baru",
            "gambar Dog",
            "hapus Dog",
        ],
        "jawaban": 0,
        "jelasin": "Pakai 'from ... import ...' artinya kita pinjam cetakan Dog dari file lain!",
    },
    {
        "topik": "2. Jurus Rahasia (def & return)",
        "materi": (
            "'def' itu cara bikin JURUS yang dikasih nama, biar gampang dipanggil!\n"
            "Kalau jurusnya ngasih hasil balik, kita pakai kata 'return'.\n\n"
            "Contoh jurus menghitung nilai:\n"
            "  def kali_dua(angka):\n"
            "      return angka * 2       # kasih balik hasilnya!"
        ),
        "soal": "Kalau kita panggil jurus kali_dua(5), berapa angka yang dikasih balik?",
        "pilihan": ["5", "7", "10", "2"],
        "jawaban": 2,
        "jelasin": "Angka 5 masuk ke jurus kali_dua, lalu 5 x 2 = 10 dikasih balik oleh 'return'!",
    },
    {
        "topik": "3. Cetakan & Kue (Class & Object)",
        "materi": (
            "• CLASS = cetakan kue kucing (baru desainnya aja, belum bisa dimainin).\n"
            "• OBJECT = kue kucing beneran yang udah dicetak dan hidup!\n\n"
            "Contoh:\n"
            "  class Cat(Pet): ...        # Ini CETAKAN kucingnya\n"
            "  kucingku = Cat('Mochi')    # Ini KUCING beneran namanya Mochi!"
        ),
        "soal": "Dari tulisan 'hewan = Cat(\"Oyen\")', mana yang jadi hewan benerannya (Object)?",
        "pilihan": [
            "hewan (kucing Oyen yang baru dibuat)",
            "Cat (cetakannya saja)",
            "Kata 'class'",
            "Tanda sama dengan =",
        ],
        "jawaban": 0,
        "jelasin": "Cat adalah cetakannya (Class), nah 'hewan' adalah kucing Oyen benerannya (Object)!",
    },
    {
        "topik": "4. Hari Lahir ( __init__ & self )",
        "materi": (
            "• __init__ = momen si kucing BARU LAHIR! Otomatis ngisi data awalnya.\n"
            "• self = artinya 'AKU SENDIRI', biar data Mochi nggak ketukar sama kucing lain.\n\n"
            "Contoh pas Mochi lahir:\n"
            "  def __init__(self, name):\n"
            "      self.__name = name     # namaku sendiri\n"
            "      self.__fullness = 50   # perutku setengah kenyang"
        ),
        "soal": "Pas kucing baru dibuat, bagian mana yang otomatis ngisi nama dan perutnya?",
        "pilihan": [
            "__init__",
            "import",
            "Button",
            "mainloop",
        ],
        "jawaban": 0,
        "jelasin": "__init__ langsung jalan otomatis tepat saat si kucing lahir untuk ngisi data awalnya!",
    },
    {
        "topik": "5. Celengan Gembok (Encapsulation)",
        "materi": (
            "Biar nggak ada yang curang ngubah nilai kenyang atau XP sembarangan,\n"
            "datanya digembok pakai 2 garis bawah (__) di depannya!\n\n"
            "Contoh:\n"
            "  self.__fullness = 50       # DIGEMBOK! Nggak bisa diubah langsung\n"
            "  pet.get_fullness()         # buat NGINTIP isi perutnya\n"
            "  pet.set_fullness(100)      # buat NGISI dengan aman (maksimal 100)"
        ),
        "soal": "Kenapa rasa kenyang Mochi digembok pakai '__' dan dijaga sama set_fullness()?",
        "pilihan": [
            "Supaya angkanya aman dan nggak bisa diisi angka aneh (kayak minus atau 9999)",
            "Supaya warna kucingnya berubah jadi ungu",
            "Supaya layarnya langsung mati",
            "Supaya Mochi nggak bisa makan",
        ],
        "jawaban": 0,
        "jelasin": "Betul! Dengan digembok (Encapsulation), nilai kenyang selalu terjaga rapi antara 0 sampai 100!",
    },
    {
        "topik": "6. Keluarga Hewan (Inheritance & Polymorphism)",
        "materi": (
            "• WARISAN (Inheritance): Anak mewarisi sifat orang tuanya!\n"
            "  class Cat(Pet): -> Kucing otomatis bisa makan & naik level kayak Pet.\n"
            "• BEDA BENTUK (Polymorphism): Nama method-nya sama, tapi hasilnya beda:\n"
            "  Cat.get_emoji() -> '🐱'   |   Dog.get_emoji() -> '🐶'"
        ),
        "soal": "Kalau kamu bikin anak Pet baru yaitu 'Bebek' dan get_emoji()-nya '🦆', itu contoh apa?",
        "pilihan": [
            "Polymorphism (nama sama get_emoji(), tapi hasilnya beda)",
            "Import",
            "Progressbar",
            "mainloop",
        ],
        "jawaban": 0,
        "jelasin": "Yeay! Meski sama-sama anak Pet, Bebek punya emoji sendiri (🦆). Nama method-nya sama tapi hasilnya beda — itu Polymorphism!",
    },
    {
        "topik": "7. Bikin Layar & Tombol (GUI Tkinter)",
        "materi": (
            "GUI itu tampilan yang bisa kita lihat dan klik, kayak jendela & tombol!\n"
            "Di Python, kita pakai alat bernama Tkinter:\n"
            "• tk.Label  = buat nulis teks atau pasang gambar kucing\n"
            "• tk.Button = tombol yang bisa diklik (pakai command=... biar jalan pas diklik)\n"
            "• root.after(5000, ...) = alarm otomatis tiap 5 detik biar Mochi lapar!"
        ),
        "soal": "Kalau kita mau bikin tombol 'Kasih Makan' yang bisa diklik di layar, pakai apa?",
        "pilihan": [
            "tk.Button",
            "tk.Label",
            "import random",
            "class Cat",
        ],
        "jawaban": 0,
        "jelasin": "tk.Button bikin tombol yang bisa diklik! Kalau tk.Label itu buat tulisan atau gambar.",
    },
    {
        "topik": "8. Antri Es Krim (Queue)",
        "materi": (
            "Bayangin lagi ANTRI beli es krim: yang datang duluan, dilayani duluan!\n"
            "Di ngoding, antrian ini namanya QUEUE.\n\n"
            "  • enqueue() -> masuk antrian di paling BELAKANG\n"
            "  • dequeue() -> keluar antrian dari paling DEPAN"
        ),
        "soal": "Kalau Budi antri duluan, lalu Ani datang belakangan, siapa yang dapet es krim duluan?",
        "pilihan": [
            "Budi (yang masuk duluan, keluar duluan!)",
            "Ani",
            "Dua-duanya nggak dapet",
            "Penjualnya pergi",
        ],
        "jawaban": 0,
        "jelasin": "Bener banget! Budi datang duluan jadi dilayani duluan. Materi belajar ini juga pakai Queue biar urut 1 sampai 8!",
    },
]
