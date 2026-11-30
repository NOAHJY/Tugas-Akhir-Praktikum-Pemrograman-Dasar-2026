# =============================================================================
# FILE: game/rpsView.py
# PERAN: "TAMPILAN" game Suit / RPS — semua yang dilihat & diklik user saat main.
# =============================================================================
#
# // Layar ini ditempel langsung ke jendela yang SAMA (root), bukan jendela baru.
# // Nggak ada logika game di sini — semuanya dikirim ke RpsManager.
#
# // KONSEP YANG DITUNJUKKAN:
# //   ✅ CALLBACK (saat_selesai dititipkan dari app.py)
# //   ✅ LOOP dengan CLOSURE (tombol dibuat di loop, tiap tombol ingat pilihannya sendiri)
# //   ✅ DISABLE WIDGET (tombol dikunci saat koin habis)
# //   ✅ DESTROY FRAME (tutup layar saat user selesai)
#
# // ================================================================
# // CARA UBAH XP PER MENANG  → ganti XP_PER_MENANG
# // CARA UBAH WARNA TOMBOL   → ganti list warna_tombol di __init__
# // CARA UBAH WARNA TEMA     → ganti BG_LAYAR, BG_KARTU, TEKS_UTAMA
# // ================================================================
#
# =============================================================================


import tkinter as tk

# // Import daftar pilihan suit & class RpsManager dari file game/rpsManager.py.
from game.rpsManager import PILIHAN_SUIT, RpsManager

# // XP yang diraih tiap kemenangan satu ronde.
# // CARA UBAH: Ganti angka 10 jadi berapa pun yang kamu mau.
XP_PER_MENANG = 10

# // Warna tema dark modern.
BG_LAYAR   = "#0f172a"
BG_KARTU   = "#1e293b"
TEKS_UTAMA = "#f8fafc"
TEKS_REDUP = "#94a3b8"


# =============================================================================
# CLASS: RpsView
# =============================================================================
# // Cetakan untuk layar game Suit.
# // Object ini dibuat oleh app.py saat user memilih "Suit" dari dropdown.
#
class RpsView:

    # -------------------------------------------------------------------------
    # CONSTRUCTOR: __init__
    # -------------------------------------------------------------------------
    # // Pasang semua widget layar game Suit ke dalam 'root'.
    #
    # // PARAMETER:
    # //   root         = jendela utama Tkinter dari app.py
    # //   saat_selesai = CALLBACK: fungsi dari app.py (dipanggil saat user klik "Selesai")
    # //                  Signature: saat_selesai(xp, skor, ronde, koin_akhir)
    # //   koin_awal    = jumlah koin pet saat ini (diteruskan dari app.py)
    #
    def __init__(self, root, saat_selesai, koin_awal=5):
        self.root         = root
        self.saat_selesai = saat_selesai   # simpan referensi callback

        # // Buat object RpsManager dengan koin awal dari pet.
        self.manager = RpsManager(koin_awal=koin_awal)

        # =====================================================================
        # FRAME UTAMA (WADAH)
        # =====================================================================
        self.wadah = tk.Frame(root, bg=BG_LAYAR, padx=24, pady=20)
        self.wadah.pack(fill="both", expand=True)

        isi = tk.Frame(self.wadah, bg=BG_LAYAR)
        isi.pack(expand=True, fill="x")

        # // Header: judul + nomor ronde (diupdate tiap ronde).
        self.label_info = tk.Label(
            isi,
            text="✊✋✌️ Suit (Rock Paper Scissors)  •  Ronde 0",
            bg=BG_LAYAR,
            fg="#60a5fa",
            font=("Arial", 10, "bold"),
            anchor="w",
        )
        self.label_info.pack(fill="x", pady=(0, 8))

        # =====================================================================
        # KARTU ARENA SUIT
        # =====================================================================
        kartu = tk.Frame(
            isi,
            bg=BG_KARTU,
            padx=20,
            pady=20,
            highlightbackground="#334155",
            highlightthickness=1,
        )
        kartu.pack(fill="x", pady=(0, 14))

        # // Label koin: ditampilkan besar dan kuning biar mencolok.
        self.label_koin = tk.Label(
            kartu,
            text=f"🪙 Koin Kamu: {self.manager.get_coins()}",
            bg=BG_KARTU,
            fg="#fbbf24",   # kuning
            font=("Arial", 13, "bold"),
        )
        self.label_koin.pack(pady=(0, 8))

        # // Label VS: nampilin "Kamu: Batu ✊  vs  Bot: Gunting ✌️" setelah ronde.
        self.label_vs = tk.Label(
            kartu,
            text="Pilih Batu, Gunting, atau Kertas!",
            bg=BG_KARTU,
            fg=TEKS_UTAMA,
            font=("Arial", 13, "bold"),
            wraplength=420,
        )
        self.label_vs.pack(pady=(2, 10))

        # // Label hasil: tampilkan menang/kalah/seri + info koin.
        # // Warna background berubah tiap ronde.
        self.label_hasil = tk.Label(
            kartu,
            text="Menang: +2 🪙 (+10 XP)  •  Kalah: -1 🪙  •  Seri: 0 🪙",
            bg="#334155",
            fg="#e2e8f0",
            font=("Arial", 10, "bold"),
            padx=12,
            pady=10,
            wraplength=400,
        )
        self.label_hasil.pack(fill="x", pady=(4, 10))

        # // Label skor: jumlah menang & total XP sejauh ini.
        self.label_skor = tk.Label(
            kartu,
            text="Menang: 0   •   Total XP: 0",
            bg=BG_KARTU,
            fg=TEKS_REDUP,
            font=("Arial", 10, "bold"),
        )
        self.label_skor.pack()

        # =====================================================================
        # TOMBOL PILIHAN SUIT (dibuat dalam LOOP dengan CLOSURE)
        # =====================================================================
        # // TEKNIK CLOSURE DALAM LOOP:
        # //   Kalau kita tulis:   command=lambda: self.pilih(pilihan)
        # //   Semua tombol akan pakai nilai 'pilihan' TERAKHIR di loop (bug klasik Python!)
        # //
        # //   Solusinya pakai "default argument capture":
        # //   command=lambda p=pilihan: self.pilih(p)
        # //   → Tiap lambda 'menangkap' nilai 'pilihan' saat itu juga (bukan nilai akhir).
        # //   Jadi Batu punya lambda-nya sendiri yang selalu kirim "Batu ✊".
        #
        baris_tombol = tk.Frame(isi, bg=BG_LAYAR)
        baris_tombol.pack(fill="x", pady=(0, 12))

        self.tombol_suit = []   # simpan referensi tombol buat di-disable saat koin habis

        # // 3 warna tombol: biru, ungu, pink — satu per pilihan.
        warna_tombol = [
            ("#3b82f6", "#2563eb"),   # Batu   → biru
            ("#8b5cf6", "#7c3aed"),   # Gunting → ungu
            ("#ec4899", "#db2777"),   # Kertas  → pink
        ]

        # // Loop: buat tombol untuk tiap elemen di PILIHAN_SUIT.
        # // zip() = gabungkan dua list jadi pasangan: (pilihan, warna)
        for pilihan, (warna, warna_aktif) in zip(PILIHAN_SUIT, warna_tombol):
            btn = tk.Button(
                baris_tombol,
                text=pilihan,
                font=("Arial", 11, "bold"),
                bg=warna,
                fg="white",
                activebackground=warna_aktif,
                activeforeground="white",
                relief="flat",
                bd=0,
                highlightthickness=0,
                cursor="hand2",
                # // CLOSURE PATTERN: lambda p=pilihan menangkap nilai 'pilihan' sekarang,
                # // bukan nilai terakhir setelah loop selesai.
                command=lambda p=pilihan: self.pilih(p),
            )
            btn.pack(side="left", fill="x", expand=True, padx=4, ipady=10)
            self.tombol_suit.append(btn)   # simpan referensi

        # // Tombol Selesai: user klik ini kalau mau berhenti main dan simpan hasil.
        tk.Button(
            isi,
            text="✅ Selesai & Simpan XP / Koin 🎉",
            font=("Arial", 11, "bold"),
            bg="#10b981",
            fg="white",
            activebackground="#059669",
            activeforeground="white",
            relief="flat",
            bd=0,
            highlightthickness=0,
            cursor="hand2",
            command=self.selesai,   # REFERENSI (tanpa ()!)
        ).pack(fill="x", padx=24, pady=4, ipady=8)

        # // Cek koin di awal — kalau koin sudah 0 dari awal, langsung kunci tombol.
        self._cek_koin()

    # =========================================================================
    # METHOD: _cek_koin  (Kunci tombol suit jika koin habis)
    # =========================================================================
    # // Dipanggil tiap akhir ronde dan saat pertama kali layar dibuat.
    # // Kalau can_play() return False → kunci semua tombol suit & tampilkan pesan.
    #
    def _cek_koin(self):
        if not self.manager.can_play():
            # // Disable semua tombol suit (nggak bisa diklik lagi).
            for btn in self.tombol_suit:
                btn.config(state="disabled", bg="#475569")   # warna abu = tanda dikunci
            # // Tampilkan pesan instruksi.
            self.label_hasil.config(
                text="🪙 Koin habis! Klik Selesai lalu main Belajar & Quiz buat cari koin lagi.",
                bg="#7f1d1d",    # latar merah tua
                fg="#fecaca",    # teks merah muda
            )

    # =========================================================================
    # METHOD: pilih  (Proses satu ronde)
    # =========================================================================
    # // Dipanggil saat user klik salah satu tombol suit.
    # // Kirim pilihan ke manager → terima hasil → update semua label.
    #
    # // PARAMETER:
    # //   pilihan_user = string pilihan user, misal "Batu ✊"
    #
    def pilih(self, pilihan_user):
        # // Minta RpsManager proses satu ronde. Return: (hasil, pilihan_bot).
        hasil, pilihan_bot = self.manager.main(pilihan_user)

        # // Kalau koin terlanjur habis (misalnya dipanggil di luar normal), tolak.
        if hasil == "habis":
            self._cek_koin()
            return

        # // Baca data terbaru dari manager lewat GETTER.
        ronde = self.manager.get_round()
        skor  = self.manager.get_score()
        koin  = self.manager.get_coins()
        xp    = skor * XP_PER_MENANG   # hitung total XP sejauh ini

        # // Update semua label tampilan.
        self.label_info.config(
            text=f"✊✋✌️ Suit (Rock Paper Scissors)  •  Ronde {ronde}"
        )
        self.label_koin.config(text=f"🪙 Koin Kamu: {koin}")
        self.label_vs.config(text=f"Kamu: {pilihan_user}   vs   Bot: {pilihan_bot}")

        # // Tampilkan hasil ronde dengan warna berbeda.
        if hasil == "menang":
            self.label_hasil.config(
                text=f"✅ Kamu MENANG! (+2 🪙, +{XP_PER_MENANG} XP)",
                bg="#14532d",   # hijau tua
                fg="#bbf7d0",   # hijau muda
            )
        elif hasil == "kalah":
            self.label_hasil.config(
                text="❌❌ Kamu KALAH! (-1 🪙)",
                bg="#7f1d1d",   # merah tua
                fg="#fecaca",   # merah muda
            )
        else:  # seri
            self.label_hasil.config(
                text="🤝 SERI! (0 🪙)",
                bg="#334155",   # abu netral
                fg="#f8fafc",
            )

        self.label_skor.config(text=f"Menang: {skor}   •   Total XP: {xp}")

        # // Cek koin lagi — kalau baru habis di ronde ini, langsung kunci tombol.
        self._cek_koin()

    # =========================================================================
    # METHOD: selesai  (Tutup layar game & panggil CALLBACK)
    # =========================================================================
    # // Dipanggil saat user klik tombol "✅ Selesai & Simpan XP / Koin".
    # //
    # // CARA KERJA:
    # //   1. Ambil data akhir dari manager
    # //   2. DESTROY layar game (hapus seluruh frame dari jendela)
    # //   3. Panggil callback saat_selesai() → app.py akan simpan koin & buka PetView
    #
    def selesai(self):
        skor       = self.manager.get_score()
        ronde      = self.manager.get_round()
        xp         = skor * XP_PER_MENANG
        koin_akhir = self.manager.get_coins()

        # // Hapus seluruh frame layar game dari jendela.
        self.wadah.destroy()

        # // PANGGIL CALLBACK: Kasih tahu app.py bahwa game sudah selesai.
        # // app.py menerima: (xp, skor, ronde, koin_akhir)
        # //   → Menyimpan koin_akhir ke pet via pet.set_coins()
        # //   → Memberikan hadiah XP ke pet via petView.kasih_hadiah()
        self.saat_selesai(xp, skor, ronde, koin_akhir)
