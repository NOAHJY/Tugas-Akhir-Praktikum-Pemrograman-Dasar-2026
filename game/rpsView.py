# // FUNGSI FILE INI: "TAMPILAN" game Suit / Rock Paper Scissors (Dark Mode) dengan sistem Koin.
# // Nempel di jendela yang sama (root), nggak buka jendela baru.

import tkinter as tk
from game.rpsManager import PILIHAN_SUIT, RpsManager

XP_PER_MENANG = 10

BG_LAYAR = "#0f172a"
BG_KARTU = "#1e293b"
TEKS_UTAMA = "#f8fafc"
TEKS_REDUP = "#94a3b8"


class RpsView:

    def __init__(self, root, saat_selesai, koin_awal=5):
        self.root = root
        self.saat_selesai = saat_selesai
        self.manager = RpsManager(koin_awal=koin_awal)

        self.wadah = tk.Frame(root, bg=BG_LAYAR, padx=24, pady=20)
        self.wadah.pack(fill="both", expand=True)

        isi = tk.Frame(self.wadah, bg=BG_LAYAR)
        isi.pack(expand=True, fill="x")

        self.label_info = tk.Label(
            isi,
            text="✊✋✌️ Suit (Rock Paper Scissors)  •  Ronde 0",
            bg=BG_LAYAR,
            fg="#60a5fa",
            font=("Arial", 10, "bold"),
            anchor="w",
        )
        self.label_info.pack(fill="x", pady=(0, 8))

        # // KARTU ARENA SUIT
        kartu = tk.Frame(
            isi,
            bg=BG_KARTU,
            padx=20,
            pady=20,
            highlightbackground="#334155",
            highlightthickness=1,
        )
        kartu.pack(fill="x", pady=(0, 14))

        self.label_koin = tk.Label(
            kartu,
            text=f"🪙 Koin Kamu: {self.manager.get_coins()}",
            bg=BG_KARTU,
            fg="#fbbf24",
            font=("Arial", 13, "bold"),
        )
        self.label_koin.pack(pady=(0, 8))

        self.label_vs = tk.Label(
            kartu,
            text="Pilih Batu, Gunting, atau Kertas!",
            bg=BG_KARTU,
            fg=TEKS_UTAMA,
            font=("Arial", 13, "bold"),
            wraplength=420,
        )
        self.label_vs.pack(pady=(2, 10))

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

        self.label_skor = tk.Label(
            kartu,
            text="Menang: 0   •   Total XP: 0",
            bg=BG_KARTU,
            fg=TEKS_REDUP,
            font=("Arial", 10, "bold"),
        )
        self.label_skor.pack()

        # // TOMBOL PILIHAN SUIT
        baris_tombol = tk.Frame(isi, bg=BG_LAYAR)
        baris_tombol.pack(fill="x", pady=(0, 12))

        self.tombol_suit = []
        warna_tombol = [("#3b82f6", "#2563eb"), ("#8b5cf6", "#7c3aed"), ("#ec4899", "#db2777")]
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
                command=lambda p=pilihan: self.pilih(p),
            )
            btn.pack(side="left", fill="x", expand=True, padx=4, ipady=10)
            self.tombol_suit.append(btn)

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
            command=self.selesai,
        ).pack(fill="x", padx=24, pady=4, ipady=8)

        self._cek_koin()

    def _cek_koin(self):
        if not self.manager.can_play():
            for btn in self.tombol_suit:
                btn.config(state="disabled", bg="#475569")
            self.label_hasil.config(
                text="🪙 Koin habis! Klik Selesai lalu main Belajar & Quiz buat cari koin lagi.",
                bg="#7f1d1d",
                fg="#fecaca",
            )

    def pilih(self, pilihan_user):
        hasil, pilihan_bot = self.manager.main(pilihan_user)
        if hasil == "habis":
            self._cek_koin()
            return

        ronde = self.manager.get_round()
        skor = self.manager.get_score()
        koin = self.manager.get_coins()
        xp = skor * XP_PER_MENANG

        self.label_info.config(text=f"✊✋✌️ Suit (Rock Paper Scissors)  •  Ronde {ronde}")
        self.label_koin.config(text=f"🪙 Koin Kamu: {koin}")
        self.label_vs.config(text=f"Kamu: {pilihan_user}   vs   Bot: {pilihan_bot}")

        if hasil == "menang":
            self.label_hasil.config(
                text=f"✅ Kamu MENANG! (+2 🪙, +{XP_PER_MENANG} XP)", bg="#14532d", fg="#bbf7d0"
            )
        elif hasil == "kalah":
            self.label_hasil.config(text="❌❌ Kamu KALAH! (-1 🪙)", bg="#7f1d1d", fg="#fecaca")
        else:
            self.label_hasil.config(text="🤝 SERI! (0 🪙)", bg="#334155", fg="#f8fafc")

        self.label_skor.config(text=f"Menang: {skor}   •   Total XP: {xp}")
        self._cek_koin()

    def selesai(self):
        skor = self.manager.get_score()
        ronde = self.manager.get_round()
        xp = skor * XP_PER_MENANG
        koin_akhir = self.manager.get_coins()
        self.wadah.destroy()
        self.saat_selesai(xp, skor, ronde, koin_akhir)
