# =============================================================================
# FILE: quiz/quizView.py
# PERAN: "TAMPILAN" layar Belajar & Quiz — semua yang dilihat user saat belajar.
# =============================================================================
#
# // Layar ini ditempel langsung ke jendela yang SAMA (root), bukan jendela baru.
# // Tiap langkah menampilkan: (1) Kartu Materi, (2) Soal, (3) Hasil ✅/❌
#
# // KONSEP YANG DITUNJUKKAN:
# //   ✅ CALLBACK (saat_selesai dititipkan dari app.py)
# //   ✅ STATE MACHINE (tombol "Cek Jawaban" berubah jadi "Lanjut" setelah dijawab)
# //   ✅ QUEUE (soal ditarik satu per satu dari QuizManager)
# //   ✅ GUI Tkinter (Radiobutton, Label, Frame, Button)
#
# // ================================================================
# // CARA UBAH XP PER BENAR     → ganti XP_PER_BENAR
# // CARA UBAH WARNA TEMA       → ganti BG_LAYAR, BG_KARTU, TEKS_UTAMA
# // CARA UBAH TEKS TOMBOL      → cari self.tombol_aksi.config(text=...)
# // ================================================================
#
# =============================================================================


import tkinter as tk
from tkinter import messagebox

# // Import "otak" quiz. QuizView hanya ngurusin tampilan, QuizManager yang urus logika.
from quiz.quizManager import QuizManager

# // Hadiah XP untuk setiap jawaban benar.
# // CARA UBAH: Ganti angka 10 jadi berapa pun yang kamu mau.
XP_PER_BENAR = 10

# // Warna tema dark modern (sama dengan petView.py biar konsisten).
BG_LAYAR  = "#0f172a"
BG_KARTU  = "#1e293b"
TEKS_UTAMA = "#f8fafc"


# =============================================================================
# CLASS: QuizView
# =============================================================================
# // Cetakan untuk layar Belajar & Quiz.
# // Object ini dibuat oleh app.py saat user memilih "Belajar & Quiz".
#
class QuizView:

    # -------------------------------------------------------------------------
    # CONSTRUCTOR: __init__
    # -------------------------------------------------------------------------
    # // Pasang semua widget layar quiz ke dalam 'root' (jendela yang sama dengan petView).
    #
    # // PARAMETER:
    # //   root         = jendela utama Tkinter (tk.Tk) dari app.py
    # //   saat_selesai = CALLBACK: fungsi dari app.py yang dipanggil setelah semua soal habis
    # //                  Signature: saat_selesai(xp, skor, total)
    #
    def __init__(self, root, saat_selesai):
        self.root = root

        # // SIMPAN REFERENSI CALLBACK: Ini adalah fungsi yang akan dipanggil nanti.
        # // Saat ini QuizView tidak tahu apa isi fungsinya — itu urusan app.py.
        # // Pola ini disebut CALLBACK: "Panggil fungsi titipan ini kalau udah selesai."
        self.saat_selesai = saat_selesai

        # // Buat object QuizManager (yang pegang antrian soal & logika).
        self.manager = QuizManager()

        # // VARIABEL STATE:
        # //   langkah_aktif = soal yang sedang ditampilkan sekarang (dictionary)
        # //   sudah_jawab   = apakah user sudah mengklik "Cek Jawaban" di soal ini?
        # //
        # // STATE MACHINE: Tombol "Cek Jawaban" punya 2 mode:
        # //   Mode 1 (sudah_jawab=False): Klik → proses jawaban & tampilkan hasil
        # //   Mode 2 (sudah_jawab=True):  Klik → lanjut ke soal berikutnya atau selesai
        self.langkah_aktif = None
        self.sudah_jawab   = False

        # =====================================================================
        # FRAME UTAMA (WADAH): Kotak pembungkus seluruh isi layar quiz.
        # =====================================================================
        # // Dibuat langsung di root (jendela yang sama).
        # // .pack(fill="both", expand=True) = penuhi seluruh ruang jendela.
        # // Saat selesai, self.wadah.destroy() menghapus seluruh layar quiz.
        self.wadah = tk.Frame(root, bg=BG_LAYAR, padx=24, pady=16)
        self.wadah.pack(fill="both", expand=True)

        isi = tk.Frame(self.wadah, bg=BG_LAYAR)
        isi.pack(expand=True, fill="x")

        # =====================================================================
        # HEADER: Topik & nomor langkah (progres belajar)
        # =====================================================================
        self.label_info = tk.Label(
            isi,
            bg=BG_LAYAR,
            fg="#60a5fa",          # biru cerah buat header
            font=("Arial", 10, "bold"),
            anchor="w",
        )
        self.label_info.pack(fill="x", pady=(0, 8))

        # =====================================================================
        # KARTU MATERI: Kotak gelap berisi penjelasan pelajaran.
        # =====================================================================
        # // highlightbackground + highlightthickness = simulasi border tipis.
        # // wraplength = batas lebar teks sebelum pindah baris otomatis.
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

        # =====================================================================
        # SOAL: Pertanyaan yang harus dijawab user.
        # =====================================================================
        self.label_soal = tk.Label(
            isi,
            bg=BG_LAYAR,
            fg=TEKS_UTAMA,
            font=("Arial", 12, "bold"),
            wraplength=460,
            justify="left",
            anchor="w",
        )
        self.label_soal.pack(fill="x", pady=(0, 8))

        # =====================================================================
        # PILIHAN JAWABAN: 4 Radiobutton (hanya bisa pilih satu).
        # =====================================================================
        # // tk.IntVar() = variabel Tkinter yang menyimpan angka.
        # // Tiap Radiobutton punya 'value' (nomor). Saat diklik, nilai IntVar
        # // otomatis berubah ke value tombol itu.
        # // Value -1 berarti belum ada yang dipilih.
        self.pilihan_user    = tk.IntVar(value=-1)
        self.tombol_pilihan  = []   # list buat simpan referensi 4 Radiobutton

        for nomor in range(4):   # loop 4 kali buat bikin 4 pilihan
            tombol = tk.Radiobutton(
                isi,
                variable=self.pilihan_user,   # semua Radiobutton share satu IntVar
                value=nomor,                  # nilai tiap tombol (0, 1, 2, 3)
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
            self.tombol_pilihan.append(tombol)   # simpan referensi buat di-disable nanti

        # =====================================================================
        # KOTAK HASIL: Muncul setelah user klik "Cek Jawaban".
        # =====================================================================
        # // Warnanya berubah:
        # //   Benar → hijau gelap (#14532d) + teks hijau muda (#bbf7d0)
        # //   Salah → merah gelap (#7f1d1d) + teks merah muda (#fecaca)
        self.label_hasil = tk.Label(
            isi,
            text="",
            bg=BG_LAYAR,
            font=("Arial", 10, "bold"),
            justify="left",
            anchor="w",
            wraplength=440,
            padx=12,
            pady=10,
        )
        self.label_hasil.pack(fill="x", pady=(10, 6))

        # =====================================================================
        # TOMBOL AKSI (STATE MACHINE TOMBOL)
        # =====================================================================
        # // Tombol ini punya 2 "mode" tergantung self.sudah_jawab:
        # //   Mode 1 (sudah_jawab=False): teks "Cek Jawaban" → klik memanggil kirim()
        # //   Mode 2 (sudah_jawab=True) : teks "Lanjut ➡" / "Selesai 🎉" → klik memanggil aksi()
        # //
        # // Dua mode ini diatur oleh method aksi() di bawah.
        # // Ini disebut STATE MACHINE: satu tombol, dua perilaku tergantung kondisi.
        #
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
            command=self.aksi,   # REFERENSI (tanpa ()!) — Tkinter panggil ini saat diklik
        )
        self.tombol_aksi.pack(fill="x", padx=32, pady=(8, 0), ipady=8)

        # =====================================================================
        # RESPONSIF: Sesuaikan wraplength saat jendela diubah ukurannya.
        # =====================================================================
        # // <Configure> event dipancarkan tiap kali widget berubah ukuran.
        # // Fungsi 'pas_resize' dipanggil dengan parameter event yang berisi lebar baru.
        #
        def pas_resize(event):
            lebar = max(260, event.width - 30)
            self.label_materi.config(wraplength=lebar - 28)
            self.label_soal.config(wraplength=lebar)
            self.label_hasil.config(wraplength=lebar - 24)
            for tombol in self.tombol_pilihan:
                tombol.config(wraplength=lebar - 20)

        isi.bind("<Configure>", pas_resize)

        # // Tampilkan soal pertama dari antrian QuizManager.
        self.tampilin_langkah_berikutnya()

    # =========================================================================
    # METHOD: tampilin_langkah_berikutnya
    # =========================================================================
    # // Ambil soal berikutnya dari antrian QuizManager (DEQUEUE),
    # // lalu pasang teks & pilihan ke semua widget di layar.
    #
    def tampilin_langkah_berikutnya(self):
        # // Reset state: soal baru = belum dijawab.
        self.sudah_jawab   = False
        # // DEQUEUE: Ambil soal dari paling depan antrian.
        self.langkah_aktif = self.manager.dequeue()

        # // Baca info progres dari manager (lewat GETTER).
        nomor = self.manager.get_current_number()
        total = self.manager.get_total()
        topik = self.langkah_aktif["topik"]

        # // Update semua teks label.
        self.label_info.config(text=f"{topik}   •   Langkah {nomor} dari {total}")
        self.label_materi.config(text=self.langkah_aktif["materi"])
        self.label_soal.config(text=self.langkah_aktif["soal"])

        # // Pasang teks pilihan ke tiap Radiobutton & aktifkan kembali.
        for i in range(4):
            self.tombol_pilihan[i].config(
                text=self.langkah_aktif["pilihan"][i],
                state="normal",   # aktifkan tombol (mungkin di-disable di soal sebelumnya)
            )

        # // Reset: pilihan = -1 (belum pilih), hasil = kosong, tombol = "Cek Jawaban".
        self.pilihan_user.set(-1)
        self.label_hasil.config(text="", bg=BG_LAYAR)
        self.tombol_aksi.config(text="Cek Jawaban")

    # =========================================================================
    # METHOD: aksi  (DISPATCHER untuk STATE MACHINE TOMBOL)
    # =========================================================================
    # // Dipanggil tiap kali tombol aksi diklik.
    # // Memutuskan apa yang harus dilakukan berdasarkan state saat ini.
    #
    def aksi(self):
        if self.sudah_jawab:
            # // MODE 2: Sudah jawab → lanjut ke soal berikutnya atau selesaikan quiz.
            if self.manager.has_next():
                self.tampilin_langkah_berikutnya()
            else:
                self.selesai()
        else:
            # // MODE 1: Belum jawab → proses jawaban sekarang.
            self.kirim()

    # =========================================================================
    # METHOD: kirim  (Proses jawaban user)
    # =========================================================================
    # // Validasi pilihan, kirim ke manager, tampilkan hasil ✅/❌.
    #
    def kirim(self):
        # // Validasi: pastikan user sudah memilih sesuatu.
        if self.pilihan_user.get() == -1:
            messagebox.showwarning(
                "Eits!",
                "Baca materinya dulu terus pilih jawabannya ya!",
                parent=self.root,
            )
            return

        # // Kirim jawaban ke QuizManager untuk dicek. Return True/False.
        bener   = self.manager.check_answer(self.langkah_aktif, self.pilihan_user.get())
        jelasin = self.langkah_aktif["jelasin"]

        # // Disable semua Radiobutton agar user nggak bisa ganti jawaban.
        for tombol in self.tombol_pilihan:
            tombol.config(state="disabled")

        # // Tampilkan hasil: hijau kalau benar, merah kalau salah.
        if bener:
            self.label_hasil.config(
                text=f"✅ Bener banget! (+{XP_PER_BENAR} XP)\n💡 {jelasin}",
                fg="#bbf7d0",    # teks hijau muda
                bg="#14532d",    # latar hijau tua
            )
        else:
            jawaban_bener = self.langkah_aktif["pilihan"][self.langkah_aktif["jawaban"]]
            self.label_hasil.config(
                text=f"❌❌ Salah nih! Yang bener: {jawaban_bener}\n💡 {jelasin}",
                fg="#fecaca",    # teks merah muda
                bg="#7f1d1d",    # latar merah tua
            )

        # // Tandai bahwa soal ini sudah dijawab (STATE MACHINE pindah ke Mode 2).
        self.sudah_jawab = True

        # // Ganti teks tombol sesuai apakah masih ada soal berikutnya.
        if self.manager.has_next():
            self.tombol_aksi.config(text="Lanjut Materi Berikutnya ➡")
        else:
            self.tombol_aksi.config(text="Selesai & Ambil XP 🎉")

    # =========================================================================
    # METHOD: selesai  (Tutup layar quiz & panggil CALLBACK)
    # =========================================================================
    # // Dipanggil saat semua soal habis dan user klik "Selesai & Ambil XP".
    # //
    # // CARA KERJA:
    # //   1. Hitung total XP yang diraih
    # //   2. DESTROY layar quiz (hapus seluruh frame dari jendela)
    # //   3. Panggil callback saat_selesai() — ini fungsi dari app.py!
    # //      app.py akan tampilkan kembali layar pet dan berikan hadiah.
    # //
    # // WHY destroy()? Berbeda dengan PetView yang pakai pack_forget(),
    # // QuizView hanya dipakai sekali per sesi, jadi lebih bersih dihapus langsung.
    #
    def selesai(self):
        skor  = self.manager.get_score()   # jumlah jawaban benar
        total = self.manager.get_total()   # jumlah total soal
        xp    = skor * XP_PER_BENAR        # hitung total XP

        # // Hapus seluruh frame layar quiz dari jendela.
        self.wadah.destroy()

        # // PANGGIL CALLBACK: Kasih tahu app.py bahwa quiz sudah selesai.
        # // app.py akan tampilkan PetView dan berikan reward ke pet.
        self.saat_selesai(xp, skor, total)
