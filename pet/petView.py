# =============================================================================
# FILE: pet/petView.py
# PERAN: "TAMPILAN" layar Pet — semua yang kamu lihat & klik di layar utama.
# =============================================================================
#
# // File ini HANYA ngurusin tampilan. Aturan & data ada di pet/pet.py.
# // Pemisahan ini bikin kode lebih rapi: kalau mau ganti warna/tombol,
# // cukup edit file ini. Kalau mau ganti aturan naik level, edit pet.py.
#
# // ================================================================
# // CARA UBAH WARNA TEMA     → ganti variabel BG_LAYAR, BG_KARTU, TEKS_UTAMA
# // CARA UBAH KECEPATAN LAPAR → ganti LAPAR_TIAP_MS (dalam milidetik)
# // CARA TAMBAH MENU AKTIVITAS → tambah pilihan di daftar_aktivitas
# //                              dan tambah kondisi if-elif di _pilih_aktivitas()
# // CARA GANTI FOTO PET       → lihat method tampilin_gambar() &
# //                              get_image_choices() di pet/pet.py
# // ================================================================
#
# =============================================================================


import os
import tkinter as tk
from tkinter import ttk, messagebox

# // IMPORT PIL: Library buat buka & resize gambar (PNG/JPG).
# // ImageTk bikin gambar bisa dipasang di label Tkinter.
from PIL import Image, ImageTk


# // PATH FOLDER ASSETS: Lokasi folder gambar dihitung relatif dari file ini.
# // os.path.dirname(__file__) = folder tempat petView.py berada (yaitu /pet/)
# // os.path.dirname(...) lagi = naik satu level ke root project
# // Hasilnya: /home/.../tugasAkhir/assets/
IMAGE_FOLDER = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets"
)

# // KECEPATAN LAPAR: Tiap berapa milidetik kekenyangan berkurang 5 poin.
# // 5000 ms = 5 detik. Kecilkan untuk lebih cepat lapar, besarkan untuk lebih lambat.
LAPAR_TIAP_MS = 5000

# =============================================================================
# WARNA TEMA DARK MODERN — gampang diganti semua di satu tempat ini!
# =============================================================================
BG_LAYAR     = "#0f172a"   # warna latar layar utama (navy gelap)
BG_KARTU     = "#1e293b"   # warna latar kartu (sedikit lebih terang)
BORDER_KARTU = "#334155"   # warna garis tepi kartu
TEKS_UTAMA   = "#f8fafc"   # warna teks utama (hampir putih)
TEKS_REDUP   = "#94a3b8"   # warna teks sekunder (abu-abu biru)


# =============================================================================
# CLASS: PetView
# =============================================================================
# // CLASS = Cetakan untuk layar tampilan pet.
# // Object PetView dibuat oleh app.py dan langsung ditampilkan.
#
class PetView:

    # -------------------------------------------------------------------------
    # CONSTRUCTOR: __init__
    # -------------------------------------------------------------------------
    # // Ngerakit semua elemen visual (label, tombol, progressbar) saat pertama dibuat.
    #
    # // PARAMETER:
    # //   root      = jendela utama Tkinter (tk.Tk) dari app.py
    # //   pet       = object Pet/Cat/Dog yang berisi datanya
    # //   buka_quiz = CALLBACK: fungsi dari app.py yang dipanggil saat user pilih quiz
    # //   buka_rps  = CALLBACK: fungsi dari app.py yang dipanggil saat user pilih suit
    #
    def __init__(self, root, pet, buka_quiz, buka_rps=None):
        self.root     = root
        self.pet      = pet
        self.buka_quiz = buka_quiz
        self.buka_rps  = buka_rps

        # // PENTING - MEMORY MANAGEMENT:
        # // self.picture HARUS jadi variabel INSTANCE (pakai self.), bukan variabel lokal!
        # // Kalau cuma 'picture = ImageTk.PhotoImage(...)', Python akan hapus gambar
        # // dari memori setelah __init__ selesai → label jadi KOSONG/BLANK.
        # // Dengan self.picture, gambar tetap hidup selama object PetView ada.
        self.picture = None

        # // STYLE PROGRESSBAR: Tkinter default nggak support warna custom di Progressbar.
        # // Pakai ttk.Style dengan theme "clam" agar bisa dicat hijau.
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Kenyang.Horizontal.TProgressbar",
            troughcolor="#334155",    # warna latar bar (abu gelap)
            background="#22c55e",     # warna isi bar (hijau cerah)
            borderwidth=0,
            thickness=14,
        )

        # =====================================================================
        # FRAME UTAMA (WADAH): Kotak yang membungkus seluruh isi layar.
        # =====================================================================
        # // tk.Frame = kotak tak terlihat sebagai penampung widget lain.
        # // Dibuat agar seluruh layar bisa disembunyikan/ditampilkan sekaligus
        # // lewat .pack_forget() / .pack() di method sembunyi() / tampil().
        #
        self.wadah = tk.Frame(root, bg=BG_LAYAR, padx=24, pady=20)

        isi = tk.Frame(self.wadah, bg=BG_LAYAR)
        isi.pack(expand=True, fill="x")

        # =====================================================================
        # KARTU PET: Kotak gelap elegan buat nampilin foto & status pet.
        # =====================================================================
        kartu = tk.Frame(
            isi,
            bg=BG_KARTU,
            padx=20,
            pady=18,
            highlightbackground=BORDER_KARTU,
            highlightthickness=1,   # tebal garis tepi kartu
        )
        kartu.pack(fill="x", padx=12, pady=(0, 14))

        # // Label gambar: tempat foto pet atau emoji ditampilkan.
        # // font besar karena dipakai juga buat emoji (fallback kalau foto nggak ada).
        self.label_gambar = tk.Label(kartu, bg=BG_KARTU, fg=TEKS_UTAMA, font=("Arial", 72))
        self.label_gambar.pack(pady=6)

        # // Label teks: nama, level, XP, koin.
        self.label_nama  = tk.Label(kartu, bg=BG_KARTU, fg=TEKS_UTAMA, font=("Arial", 19, "bold"))
        self.label_nama.pack()

        self.label_level = tk.Label(kartu, bg=BG_KARTU, fg="#60a5fa", font=("Arial", 12, "bold"))
        self.label_level.pack(pady=(2, 0))

        self.label_xp = tk.Label(kartu, bg=BG_KARTU, fg=TEKS_REDUP, font=("Arial", 10))
        self.label_xp.pack()

        self.label_koin = tk.Label(kartu, bg=BG_KARTU, fg="#fbbf24", font=("Arial", 11, "bold"))
        self.label_koin.pack(pady=(4, 0))

        # // Label + Progressbar kekenyangan.
        tk.Label(
            kartu, text="Tingkat Kekenyangan", bg=BG_KARTU,
            fg=TEKS_UTAMA, font=("Arial", 10, "bold")
        ).pack(pady=(14, 4))

        self.bar_kenyang = ttk.Progressbar(
            kartu, maximum=100, style="Kenyang.Horizontal.TProgressbar"
        )
        self.bar_kenyang.pack(fill="x", padx=16)

        # // Label pesan: tampilkan notifikasi (naik level, sakit, dll).
        self.label_pesan = tk.Label(
            isi, text="", bg=BG_LAYAR, fg=TEKS_REDUP,
            font=("Arial", 10, "bold"), wraplength=360
        )
        self.label_pesan.pack(fill="x", pady=(0, 10))

        # =====================================================================
        # TOMBOL KASIH MAKAN
        # =====================================================================
        # // PENTING - MENGAPA command=self.kasih_makan (TANPA tanda kurung ())?
        # // Kalau ditulis command=self.kasih_makan() → fungsi langsung jalan
        # //   saat tombol DIBUAT (bukan saat diklik). Tombol pun nggak bisa diklik lagi!
        # // Dengan command=self.kasih_makan (tanpa ()) → Tkinter menyimpan REFERENSI
        # //   ke fungsi dan baru menjalankannya SAAT TOMBOL DIKLIK. ✅
        #
        tk.Button(
            isi,
            text="🍖 Kasih Makan",
            font=("Arial", 11, "bold"),
            bg="#10b981",
            fg="white",
            activebackground="#059669",
            activeforeground="white",
            relief="flat",
            bd=0,
            highlightthickness=0,
            cursor="hand2",
            command=self.kasih_makan,   # REFERENSI fungsi, bukan pemanggilan fungsi!
        ).pack(fill="x", padx=32, pady=5, ipady=8)

        # =====================================================================
        # DROPDOWN MENU AKTIVITAS
        # =====================================================================
        # // OptionMenu = widget dropdown (menu tarik-turun) di Tkinter.
        # //
        # // CARA TAMBAH MENU BARU:
        # //   1. Tambahkan string di daftar_aktivitas
        # //   2. Tambahkan kondisi if-elif di method _pilih_aktivitas() di bawah
        # //   3. Tambahkan method buka_xxx di app.py dan teruskan ke sini
        #
        daftar_aktivitas = [
            "🚀 Belajar & Quiz",
            "✊✋✌️ Suit (Batu Gunting Kertas)",
        ]
        self.aktivitas_var = tk.StringVar(value="🎮 Pilih Belajar / Game (Cari XP) ▾")

        menu_aktivitas = tk.OptionMenu(
            isi,
            self.aktivitas_var,
            *daftar_aktivitas,            # '*' artinya "buka list jadi argumen terpisah"
            command=self._pilih_aktivitas, # callback: dipanggil tiap user pilih item
        )
        menu_aktivitas.config(
            font=("Arial", 11, "bold"),
            bg="#3b82f6",
            fg="white",
            activebackground="#2563eb",
            activeforeground="white",
            relief="flat",
            bd=0,
            highlightthickness=0,
            cursor="hand2",
        )
        menu_aktivitas["menu"].config(
            bg=BG_KARTU,
            fg=TEKS_UTAMA,
            activebackground="#3b82f6",
            activeforeground="white",
            font=("Arial", 10, "bold"),
        )
        menu_aktivitas.pack(fill="x", padx=32, pady=5, ipady=8)

        # =====================================================================
        # RESPONSIF: Sesuaikan wraplength teks saat jendela diubah ukurannya.
        # =====================================================================
        # // <Configure> adalah event yang dipancarkan Tkinter tiap kali ukuran widget berubah.
        # // lambda e: ... = fungsi anonim yang langsung menerima event 'e'.
        # // e.width = lebar baru widget saat di-resize.
        #
        isi.bind("<Configure>", lambda e: self.label_pesan.config(
            wraplength=max(200, e.width - 20)
        ))

        # // Isi semua label dengan data terbaru SEBELUM layar ditampilkan.
        self.refresh()

        # =====================================================================
        # TIMER GUI: root.after() — jadwal ulang setiap 5 detik
        # =====================================================================
        # // MENGAPA root.after() dan BUKAN time.sleep()?
        # // time.sleep(5) akan mem-FREEZE seluruh aplikasi selama 5 detik!
        # // Tombol nggak bisa diklik, jendela nggak bisa di-drag — semua mati.
        # //
        # // root.after(5000, self.detak_lapar) = "Jadwalkan detak_lapar 5 detik dari sekarang,
        # //   tapi JANGAN hentikan aplikasi. Terus respons klik dan event lainnya."
        # //
        # // Di dalam detak_lapar(), after() dipanggil lagi → jadi loop tak terbatas
        # // yang ramah GUI (non-blocking). Ini adalah pola TIMER TKINTER yang benar!
        #
        self.root.after(LAPAR_TIAP_MS, self.detak_lapar)

    # =========================================================================
    # METHOD: _pilih_aktivitas
    # =========================================================================
    # // Dipanggil oleh OptionMenu saat user memilih salah satu menu.
    # // Underscore (_) di depan nama = konvensi "method internal, bukan untuk dipanggil luar".
    #
    # // CARA KERJA:
    # //   1. Reset tampilan dropdown ke teks default
    # //   2. Cek apakah pet sedang sakit → kalau iya, tampilkan peringatan & stop
    # //   3. Kalau sehat, arahkan ke layar yang sesuai (quiz atau rps)
    #
    def _pilih_aktivitas(self, pilihan):
        # // Reset dropdown ke teks placeholder setelah dipilih.
        self.aktivitas_var.set("🎮 Pilih Belajar / Game (Cari XP) ▾")

        # // Cek kondisi SAKIT: pet sakit nggak boleh main aktivitas apapun!
        # // is_sick() adalah GETTER dari pet.py (POLYMORPHISM berlaku juga di sini).
        if self.pet.is_sick():
            messagebox.showwarning(
                "Pet Sakit 🤒",
                f"{self.pet.get_name()} lagi sakit karena kekenyangan 0!\n"
                f"Kasih makan dulu biar sembuh ya 🍖",
                parent=self.root,
            )
            return   # stop, jangan lanjut ke aktivitas

        # // Routing berdasarkan pilihan user:
        if "Quiz" in pilihan:
            self.buka_quiz()          # panggil callback ke app.py → buka QuizView
        elif self.buka_rps is not None:
            self.buka_rps()           # panggil callback ke app.py → buka RpsView

    # =========================================================================
    # METHOD: tampil & sembunyi (Ganti Layar)
    # =========================================================================
    # // CARA KERJA GANTI LAYAR (tanpa buka jendela baru):
    # //   .pack()         = tampilkan wadah di dalam jendela root
    # //   .pack_forget()  = sembunyikan wadah dari jendela root (tapi NGGAK dihapus)
    # //
    # // Ini lebih efisien daripada destroy() + rebuild, karena semua widget tetap ada
    # // di memori dan bisa langsung ditampilkan kembali.
    #
    def tampil(self):
        self.wadah.pack(fill="both", expand=True)   # munculkan seluruh layar pet
        self.refresh()                               # selalu refresh data terbaru saat tampil

    def sembunyi(self):
        self.wadah.pack_forget()   # sembunyikan layar pet (sementara, nggak dihapus)

    # =========================================================================
    # METHOD: refresh
    # =========================================================================
    # // Sinkronisasi ulang semua teks label dengan data terbaru dari object pet.
    # // Dipanggil tiap: kasih makan, kembali dari quiz/rps, detak_lapar, tampil().
    #
    def refresh(self):
        # // Kalau sakit, tambahkan tanda "(SAKIT)" di nama.
        status_sakit = " 🤒 (SAKIT)" if self.pet.is_sick() else ""

        # // Update semua label teks.
        self.label_nama.config(text=f"{self.pet.get_name()}{status_sakit}")
        self.label_level.config(text=f"Level {self.pet.get_level()}")
        self.label_xp.config(
            text=f"XP: {self.pet.get_xp()} / {self.pet.xp_needed()}"
        )
        self.label_koin.config(text=f"🪙 Koin: {self.pet.get_coins()}")

        # // Update progressbar kekenyangan.
        self.bar_kenyang["value"] = self.pet.get_fullness()

        # // Tampilkan pesan merah kalau sakit.
        if self.pet.is_sick():
            self.label_pesan.config(
                text=f"🤒 {self.pet.get_name()} sakit karena kelaparan! Kasih makan dulu ya!",
                fg="#f87171",   # merah
            )
        else:
            self.label_pesan.config(fg=TEKS_REDUP)   # warna abu-abu normal

        # // Update gambar pet sesuai level & kondisi sekarang.
        self.tampilin_gambar()

    # =========================================================================
    # METHOD: tampilin_gambar
    # =========================================================================
    # // Coba tampilkan foto pet dari folder assets/ secara berurutan.
    # // Kalau semua gagal, tampilkan emoji sebagai fallback.
    #
    # // CARA KERJA:
    # //   1. Ambil daftar nama file yang mau dicoba dari get_image_choices() pet
    # //      (POLYMORPHISM: Cat & Dog punya daftar file yang berbeda!)
    # //   2. Cek satu per satu apakah file ada di folder assets/
    # //   3. Buka file pertama yang ketemu dengan PIL
    # //   4. Resize ke maksimal 160×160 piksel (thumbnail menjaga rasio)
    # //   5. Konversi ke format Tkinter (ImageTk.PhotoImage)
    # //   6. Simpan ke self.picture (WAJIB! lihat penjelasan di __init__)
    # //   7. Pasang ke label_gambar
    #
    def tampilin_gambar(self):
        # // Tentukan emoji mood untuk fallback.
        if self.pet.is_sick():
            muka = "🤒"
        elif self.pet.is_hungry():
            muka = "😢"
        else:
            muka = "😊"

        # // Cari file foto yang ada (coba dari paling spesifik ke paling umum).
        # // get_image_choices() adalah POLYMORPHISM: hasilnya beda untuk Cat & Dog.
        lokasi_ketemu = None
        for nama_file in self.pet.get_image_choices():
            lokasi = os.path.join(IMAGE_FOLDER, nama_file)
            if os.path.exists(lokasi):
                lokasi_ketemu = lokasi
                break   # stop di file pertama yang ketemu

        if lokasi_ketemu:
            # // PIL Image.open() bisa buka PNG maupun JPEG.
            gambar = Image.open(lokasi_ketemu)
            # // thumbnail() = resize PROPORSIONAL agar muat di kotak 160×160.
            gambar.thumbnail((160, 160))
            # // Simpan ke self.picture agar TIDAK dihapus oleh garbage collector Python!
            self.picture = ImageTk.PhotoImage(gambar)
            # // Pasang gambar ke label (teks dikosongkan biar nggak overlap).
            self.label_gambar.config(image=self.picture, text="")
        else:
            # // Fallback: tampilkan emoji kalau foto nggak ditemukan.
            self.label_gambar.config(image="", text=self.pet.get_emoji() + muka)

    # =========================================================================
    # METHOD: kasih_makan
    # =========================================================================
    # // Dipanggil saat user klik tombol "🍖 Kasih Makan".
    # // CALLBACK dari command= tombol di __init__ (nggak ada tanda kurung di sana!).
    #
    def kasih_makan(self):
        # // Kalau sudah penuh, tampilkan pesan dan berhenti.
        if self.pet.get_fullness() == 100:
            self.label_pesan.config(text=f"{self.pet.get_name()} udah kenyang banget kok!")
            return

        # // Kasih makan via method pet.feed() — return True kalau naik level.
        naik_level = self.pet.feed()
        self.label_pesan.config(text=f"{self.pet.get_name()} udah dikasih makan! 🍖")
        self.refresh()   # update tampilan dengan data terbaru

        if naik_level:
            self.umumin_naik_level()   # munculin pop-up selamat!

    # =========================================================================
    # METHOD: kasih_hadiah
    # =========================================================================
    # // Dipanggil oleh app.py setelah user selesai Quiz atau RPS.
    # // Memberikan XP ke pet dan menampilkan ringkasan hasilnya.
    #
    # // PARAMETER:
    # //   xp         = jumlah XP yang diberikan
    # //   skor       = jumlah benar/menang
    # //   total      = jumlah total soal/ronde
    # //   koin_bonus = koin ekstra (hanya dari Quiz: 1 per benar)
    #
    def kasih_hadiah(self, xp, skor, total=5, koin_bonus=0):
        naik_level = self.pet.gain_xp(xp)   # berikan XP ke pet
        if koin_bonus > 0:
            self.pet.add_coins(koin_bonus)   # tambah koin dari quiz
            self.label_pesan.config(
                text=f"Skor: {skor}/{total}. Dapet {xp} XP & +{koin_bonus} 🪙!"
            )
        else:
            self.label_pesan.config(text=f"Skor: {skor}/{total}. Dapet {xp} XP!")
        self.refresh()

        if naik_level:
            self.umumin_naik_level()

    # =========================================================================
    # METHOD: umumin_naik_level
    # =========================================================================
    # // Tampilkan pop-up selamat naik level.
    # // messagebox.showinfo() = kotak dialog modal dari Tkinter.
    #
    def umumin_naik_level(self):
        messagebox.showinfo(
            "Naik Level!",
            f"Yeay! {self.pet.get_name()} sekarang naik ke Level {self.pet.get_level()}! 🎉",
        )

    # =========================================================================
    # METHOD: detak_lapar  (TIMER CALLBACK)
    # =========================================================================
    # // Ini adalah fungsi TIMER CALLBACK — dipanggil otomatis oleh Tkinter
    # // setiap LAPAR_TIAP_MS milidetik (default: 5 detik).
    #
    # // POLA TIMER TKINTER:
    # //   1. Fungsi ini jalan (pet makin lapar, layar di-refresh)
    # //   2. Di akhir fungsi, root.after() dijadwalkan lagi → loop tanpa akhir
    # //   3. Loop ini TIDAK memblokir GUI — user tetap bisa klik tombol
    #
    def detak_lapar(self):
        self.pet.get_hungrier()          # kurangi kekenyangan via method pet
        self.refresh()                   # update tampilan
        self.root.after(LAPAR_TIAP_MS, self.detak_lapar)   # jadwalkan ulang → loop
