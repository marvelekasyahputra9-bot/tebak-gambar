# ======================
# 🎮 TEBAK GAMBAR PYTHON - FINAL EDITION
# ======================

# Fungsi warna teks
def warna(teks, kode):
    warna_kode = {
        "red": "\033[91m",
        "green": "\033[92m",
        "yellow": "\033[93m",
        "blue": "\033[94m",
        "magenta": "\033[95m",
        "cyan": "\033[96m",
        "reset": "\033[0m"
    }
    return f"{warna_kode.get(kode, '')}{teks}{warna_kode['reset']}"

# Bersihkan layar sederhana
def clear():
    print("\n" * 50)

# ======================
# DATA SOAL (10)
# ======================
soal = [
    {"gambar": "🐄 + 🌙", "jawaban": "susu", "petunjuk": ["Dari hewan berkaki empat.", "Berwarna putih.", "Sering diminum pagi hari."]},
    {"gambar": "🍚 + 🔥 + 🍳", "jawaban": "nasi goreng", "petunjuk": ["Makanan khas Indonesia.", "Dimasak di wajan.", "Biasanya ditambah telur."]},
    {"gambar": "💻 + ☕", "jawaban": "programmer", "petunjuk": ["Suka begadang.", "Kerja di depan komputer.", "Suka kopi."]},
    {"gambar": "🦷 + 👨‍⚕️", "jawaban": "dokter gigi", "petunjuk": ["Profesi di bidang kesehatan.", "Menangani gigi.", "Tempatmu saat gigi sakit."]},
    {"gambar": "🌕 + 🐺", "jawaban": "serigala", "petunjuk": ["Hewan buas.", "Melolong di malam hari.", "Sering muncul di film horor."]},
    {"gambar": "🚗 + ⛽", "jawaban": "bensin", "petunjuk": ["Cairan mudah terbakar.", "Dibutuhkan kendaraan.", "Dibeli di SPBU."]},
    {"gambar": "⚡ + 🐭 + 🎮", "jawaban": "pikachu", "petunjuk": ["Karakter kuning.", "Dari Pokémon.", "Bisa mengeluarkan listrik."]},
    {"gambar": "📚 + 🎓", "jawaban": "sekolah", "petunjuk": ["Tempat belajar.", "Ada guru dan murid.", "Wajib sejak kecil."]},
    {"gambar": "🔥 + 🌋 + 🌍", "jawaban": "gunung berapi", "petunjuk": ["Terbentuk dari magma.", "Kadang meletus.", "Contohnya Merapi."]},
    {"gambar": "🌈 + 💧 + 🏞️", "jawaban": "air terjun", "petunjuk": ["Air jatuh dari ketinggian.", "Kadang muncul pelangi.", "Tempat wisata alam."]}
]

# ======================
# VARIABEL GLOBAL
# ======================
high_score = {"nama": None, "skor": 0}

# ======================
# GAME LOGIC
# ======================
def main():
    global high_score
    clear()
    print(warna("=== 🎮 SELAMAT DATANG DI GAME TEBAK GAMBAR ===", "cyan"))
    nama = input("\nMasukkan nama kamu: ").strip() or "Pemain"

    clear()
    print(warna(f"Halo, {nama}! 👋", "yellow"))
    print(warna("\n📜 PERATURAN PERMAINAN:", "cyan"))
    print("1️⃣ Jawaban benar tanpa petunjuk → +10 poin.")
    print("2️⃣ Setiap kali minta petunjuk → -2 poin (dipotong di akhir).")
    print("3️⃣ Kamu bisa skip soal maksimal 2 kali tanpa potong skor.")
    print("4️⃣ Kamu punya 3 kesempatan menjawab setiap soal.")
    print("5️⃣ Total skor akhir = (jawaban benar × 10) - (petunjuk × 2).")
    print("6️⃣ High score bisa naik atau turun tergantung hasil kamu.")
    print(warna("\n💡 Gunakan petunjuk dengan bijak dan jangan asal skip!", "yellow"))
    input(warna("\nTekan Enter untuk mulai permainan...", "magenta"))

    benar = 0
    total_hint = 0
    skip_tersisa = 2

    for i, s in enumerate(soal, start=1):
        clear()
        print(warna(f"🖼️ Soal {i} dari {len(soal)}", "yellow"))
        print(f"Gambar: {s['gambar']}")
        print(f"💬 Ketik 'hint' untuk petunjuk (-2 poin di akhir) atau 'skip' untuk lewati soal (tersisa {skip_tersisa} kali)")

        percobaan = 3
        hint_dipakai = 0

        while percobaan > 0:
            jawaban = input("\nJawabanmu: ").lower().strip()

            if jawaban == "hint":
                if hint_dipakai < len(s["petunjuk"]):
                    print(warna(f"💡 Petunjuk: {s['petunjuk'][hint_dipakai]}", "cyan"))
                    hint_dipakai += 1
                    total_hint += 1
                else:
                    print(warna("⚠️ Semua petunjuk sudah digunakan!", "red"))

            elif jawaban == "skip":
                if skip_tersisa > 0:
                    skip_tersisa -= 1
                    print(warna("⏭️ Soal dilewati!", "magenta"))
                    input(warna("Tekan Enter untuk lanjut ke soal berikutnya...", "yellow"))
                    break
                else:
                    print(warna("🚫 Tidak bisa skip lagi!", "red"))

            elif jawaban == s["jawaban"]:
                print(warna("✅ Benar! Kamu dapat +10 poin!", "green"))
                benar += 1
                input(warna("Tekan Enter untuk lanjut ke soal berikutnya...", "magenta"))
                break

            else:
                percobaan -= 1
                if percobaan > 0:
                    print(warna(f"❌ Salah! Sisa percobaan: {percobaan}", "red"))
                else:
                    print(warna(f"😢 Jawaban yang benar adalah: {s['jawaban']}", "yellow"))
                    input(warna("Tekan Enter untuk lanjut...", "magenta"))

    # ======================
    # HASIL AKHIR
    # ======================
    clear()
    print(warna("=== 🏁 HASIL PERMAINAN ===", "cyan"))
    print(f"Nama: {nama}")
    total_skor = (benar * 10) - (total_hint * 2)
    if total_skor < 0:
        total_skor = 0

    print(warna(f"✅ Jawaban Benar: {benar}", "green"))
    print(warna(f"💡 Total Petunjuk Digunakan: {total_hint}", "yellow"))
    print(warna(f"⏭️ Soal yang dilewati: {2 - skip_tersisa}", "blue"))
    print(warna(f"🎯 Skor Akhir: {total_skor}", "cyan"))

    # ======================
    # HIGH SCORE LOGIC
    # ======================
    if high_score["nama"] is None:
        high_score["nama"] = nama
        high_score["skor"] = total_skor
    else:
        if total_skor > high_score["skor"]:
            print(warna("🎉 Kamu memecahkan rekor tertinggi sebelumnya!", "green"))
            high_score["nama"] = nama
            high_score["skor"] = total_skor
        elif total_skor < high_score["skor"]:
            print(warna("📉 Skor tertinggi menurun kali ini!", "red"))
            high_score["nama"] = nama
            high_score["skor"] = total_skor
        else:
            print(warna("🤝 Skor kamu sama dengan rekor tertinggi!", "cyan"))

    print("\n🏆 High Score Sekarang:")
    print(warna(f"{high_score['nama']} - {high_score['skor']} poin", "yellow"))
    print(warna("\nTerima kasih sudah bermain 💖", "magenta"))

# ======================
# MAIN LOOP
# ======================
while True:
    main()
    ulang = input("\nIngin main lagi? (y/n): ").lower()
    if ulang != "y":
        print(warna("\n👋 Sampai jumpa lagi!", "cyan"))
        break
