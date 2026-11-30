# // FUNGSI FILE INI: Ini adalah "TAMPILAN" layar Belajar + Quiz (ala Brilliant.org).
# // Tiap langkah nunjukin: (1) Kartu Materi Singkat, (2) Soal Latihan, (3) Hasil ✅ / ❌❌.
# // Nempel di jendela yang SAMA (root), bukan buka jendela baru!

import tkinter as tk
from tkinter import messagebox
from quiz.quizManager import QuizManager

# // VARIABEL: Hadiah XP tiap 1 latihan yang dijawab bener.
XP_PER_BENAR = 10

# // WARNA TEMA DARK MODERN
BG_LAYAR = "#0f172a"
BG_KARTU = "#1e293b"
TEKS_UTAMA = "#f8fafc"


# // CLASS: Cetakan buat layar Belajar & Quiz.
class QuizView:

    # // CONSTRUCTOR: Pasang layar belajar ke dalam 'root' (jendela utama yang sama).
    def __init__(self, root, saat_selesai):
        self.root = root
        self.saat_selesai = saat_selesai
        self.manager = QuizManager()
        self.langkah_aktif = None
        self.sudah_jawab = False

        # // GUI FRAME: Kotak layar Belajar yang ditempel langsung ke 'root'.
        self.wadah = tk.Frame(root, bg=BG_LAYAR, padx=24, pady=16)
        self.wadah.pack(fill="both", expand=True)

        isi = tk.Frame(self.wadah, bg=BG_LAYAR)
        isi.pack(expand=True, fill="x")

        # // 1. HEADER: Nunjukin topik & progres
        self.label_info = tk.Label(isi, bg=BG_LAYAR, fg="#60a5fa", font=("Arial", 10, "bold"), anchor="w")
        self.label_info.pack(fill="x", pady=(0, 8))

        # // 2. KARTU MATERI (ALA BRILLIANT): Card gelap elegan dengan border halus.
        self.label_materi = tk.Label(
            isi,
            font=("Arial", 11),
            bg=BG_KARTU,
            fg="#e2e8f0",
            justify="left",
            anchor="w",
            padx=14,
            pady=12,
            highlightbackground="#334155",
            highlightthickness=1,
            relief="flat",
            wraplength=460,
        )
        self.label_materi.pack(fill="x", pady=(0, 14))

        # // 3. SOAL LATIHAN
        self.label_soal = tk.Label(
            isi, bg=BG_LAYAR, fg=TEKS_UTAMA, font=("Arial", 12, "bold"), wraplength=460, justify="left", anchor="w"
        )
        self.label_soal.pack(fill="x", pady=(0, 8))

        # // GUI VARIABLE & RADIOBUTTON
        self.pilihan_user = tk.IntVar(value=-1)
        self.tombol_pilihan = []
        for nomor in range(4):
            tombol = tk.Radiobutton(
                isi,
                variable=self.pilihan_user,
                value=nomor,
                font=("Arial", 10),
                bg=BG_LAYAR,
                fg="#e2e8f0",
                activebackground=BG_KARTU,
                activeforeground=TEKS_UTAMA,
                selectcolor=BG_KARTU,
                disabledforeground="#64748b",
                highlightthickness=0,
                cursor="hand2",
                anchor="w",
                justify="left",
                wraplength=440,
            )
            tombol.pack(fill="x", padx=6, pady=3)
            self.tombol_pilihan.append(tombol)

        # // 4. KOTAK HASIL: Muncul hijau + ✅ kalau bener, atau merah + ❌❌ kalau salah!
        self.label_hasil = tk.Label(
            isi, text="", bg=BG_LAYAR, font=("Arial", 10, "bold"), justify="left", anchor="w", wraplength=440, padx=12, pady=10
        )
        self.label_hasil.pack(fill="x", pady=(10, 6))

        self.tombol_aksi = tk.Button(
            isi,
            text="Cek Jawaban",
            font=("Arial", 11, "bold"),
            bg="#3b82f6",
            fg="white",
            activebackground="#2563eb",
            activeforeground="white",
            relief="flat",
            bd=0,
            highlightthickness=0,
            cursor="hand2",
            command=self.aksi,
        )
        self.tombol_aksi.pack(fill="x", padx=32, pady=(8, 0), ipady=8)

        # // RESPONSIF
        def pas_resize(event):
            lebar = max(260, event.width - 30)
            self.label_materi.config(wraplength=lebar - 28)
            self.label_soal.config(wraplength=lebar)
            self.label_hasil.config(wraplength=lebar - 24)
            for tombol in self.tombol_pilihan:
                tombol.config(wraplength=lebar - 20)

        isi.bind("<Configure>", pas_resize)

        self.tampilin_langkah_berikutnya()

    # // METHOD: Ambil langkah paling depan dari antrian QuizManager, lalu pasang ke layar.
    def tampilin_langkah_berikutnya(self):
        self.sudah_jawab = False
        self.langkah_aktif = self.manager.dequeue()

        nomor = self.manager.get_current_number()
        total = self.manager.get_total()
        topik = self.langkah_aktif["topik"]

        self.label_info.config(text=f"{topik}   •   Langkah {nomor} dari {total}")
        self.label_materi.config(text=self.langkah_aktif["materi"])
        self.label_soal.config(text=self.langkah_aktif["soal"])

        for nomor_pilihan in range(4):
            self.tombol_pilihan[nomor_pilihan].config(
                text=self.langkah_aktif["pilihan"][nomor_pilihan],
                state="normal",
            )

        self.pilihan_user.set(-1)
        self.label_hasil.config(text="", bg=BG_LAYAR)
        self.tombol_aksi.config(text="Cek Jawaban")

    def aksi(self):
        if self.sudah_jawab:
            if self.manager.has_next():
                self.tampilin_langkah_berikutnya()
            else:
                self.selesai()
        else:
            self.kirim()

    def kirim(self):
        if self.pilihan_user.get() == -1:
            messagebox.showwarning("Eits!", "Baca materinya dulu terus pilih jawabannya ya!", parent=self.root)
            return

        bener = self.manager.check_answer(self.langkah_aktif, self.pilihan_user.get())
        jelasin = self.langkah_aktif["jelasin"]

        for tombol in self.tombol_pilihan:
            tombol.config(state="disabled")

        if bener:
            self.label_hasil.config(
                text=f"✅ Bener banget! (+{XP_PER_BENAR} XP)\n💡 {jelasin}",
                fg="#bbf7d0",
                bg="#14532d",
            )
        else:
            jawaban_bener = self.langkah_aktif["pilihan"][self.langkah_aktif["jawaban"]]
            self.label_hasil.config(
                text=f"❌❌ Salah nih! Yang bener: {jawaban_bener}\n💡 {jelasin}",
                fg="#fecaca",
                bg="#7f1d1d",
            )

        self.sudah_jawab = True
        if self.manager.has_next():
            self.tombol_aksi.config(text="Lanjut Materi Berikutnya ➡")
        else:
            self.tombol_aksi.config(text="Selesai & Ambil XP 🎉")

    def selesai(self):
        skor = self.manager.get_score()
        total = self.manager.get_total()
        xp = skor * XP_PER_BENAR
        self.wadah.destroy()
        self.saat_selesai(xp, skor, total)
