# ==============================
# PERSONAL WORKOUT TRACKER
# ==============================

# data akun (dictionary: ID -> nested dict)
accounts = {}

menu = (
    "Tambah Workout",
    "Lihat Workout",
    "Update Workout",
    "Hapus Workout",
    "Logout"
)

# ------------------------------
# FUNGSI REGISTER & LOGIN
# ------------------------------
def register(accounts: dict, user_id: str, password: str, nama: str, usia: int) -> dict:
    if user_id in accounts:
        print("❌ ID sudah terdaftar.")
        return accounts
    accounts[user_id] = {
        "password": password,
        "profile": {"nama": nama, "usia": usia},
        "workouts": []  # data workout user ini
    }
    print("✅ Registrasi berhasil!")
    return accounts

def login(accounts: dict, user_id: str, password: str) -> bool:
    return user_id in accounts and accounts[user_id]["password"] == password

# ------------------------------
# FUNGSI CRUD WORKOUT
# ------------------------------
def tambah_workout(accounts: dict, user_id: str, jenis: str, durasi: int, kalori: int) -> dict:
    workout = {"jenis": jenis, "durasi": durasi, "kalori": kalori}
    accounts[user_id]["workouts"].append(workout)
    return accounts

def lihat_workout(accounts: dict, user_id: str):
    data = accounts[user_id]["workouts"]
    if not data:
        print("⚠️ Belum ada workout.")
    else:
        for i, w in enumerate(data, 1):
            print(f"{i}. {w['jenis']} - {w['durasi']} menit - {w['kalori']} kalori")

def update_workout(accounts: dict, user_id: str, idx: int, jenis: str, durasi: int, kalori: int) -> dict:
    if 0 <= idx < len(accounts[user_id]["workouts"]):
        accounts[user_id]["workouts"][idx] = {"jenis": jenis, "durasi": durasi, "kalori": kalori}
        print("✅ Workout berhasil diupdate.")
    else:
        print("❌ Index tidak valid.")
    return accounts

def hapus_workout(accounts: dict, user_id: str, idx: int) -> dict:
    if 0 <= idx < len(accounts[user_id]["workouts"]):
        accounts[user_id]["workouts"].pop(idx)
        print("✅ Workout berhasil dihapus.")
    else:
        print("❌ Index tidak valid.")
    return accounts


# ------------------------------
# MAIN PROGRAM (DINAMIS)
# ------------------------------
def main():
    while True:
        print("\n=== PERSONAL WORKOUT TRACKER ===")
        print("1. Register\n2. Login\n3. Keluar")
        pilih = input("Pilih menu: ")

        if pilih == "1":
            uid = input("Masukkan ID: ")
            pw = input("Masukkan Password: ")
            nama = input("Masukkan Nama: ")
            usia = int(input("Masukkan Usia: "))
            register(accounts, uid, pw, nama, usia)

        elif pilih == "2":
            uid = input("Masukkan ID: ")
            pw = input("Masukkan Password: ")
            if login(accounts, uid, pw):
                print(f"\n✅ Selamat datang {accounts[uid]['profile']['nama']}!\n")
                while True:
                    for i, m in enumerate(menu, 1):
                        print(f"{i}. {m}")
                    pilih_menu = input("Pilih menu: ")

                    if pilih_menu == "1":
                        jenis = input("Jenis Workout: ")
                        durasi = int(input("Durasi (menit): "))
                        kalori = int(input("Kalori: "))
                        tambah_workout(accounts, uid, jenis, durasi, kalori)

                    elif pilih_menu == "2":
                        lihat_workout(accounts, uid)

                    elif pilih_menu == "3":
                        lihat_workout(accounts, uid)
                        idx = int(input("Pilih nomor workout: ")) - 1
                        jenis = input("Jenis Workout baru: ")
                        durasi = int(input("Durasi baru: "))
                        kalori = int(input("Kalori baru: "))
                        update_workout(accounts, uid, idx, jenis, durasi, kalori)

                    elif pilih_menu == "4":
                        lihat_workout(accounts, uid)
                        idx = int(input("Pilih nomor workout yang dihapus: ")) - 1
                        hapus_workout(accounts, uid, idx)

                    elif pilih_menu == "5":
                        print("🚪 Logout berhasil.")
                        break
                    else:
                        print("❌ Menu tidak valid.")

            else:
                print("❌ Login gagal. ID/Password salah.")

        elif pilih == "3":
            print("👋 Terima kasih sudah menggunakan aplikasi!")
            break
        else:
            print("❌ Pilihan tidak valid.")

# Jalankan program
main()
