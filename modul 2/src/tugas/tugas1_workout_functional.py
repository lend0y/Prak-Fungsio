def register(accounts: dict, user_id: str, password: str, nama: str, usia: int) -> dict:
    if user_id in accounts:
        return accounts
    new_accounts = accounts.copy()
    new_accounts[user_id] = {
        "password": password,
        "profile": {"nama": nama, "usia": usia},
        "workouts": []
    }
    return new_accounts

def login(accounts: dict, user_id: str, password: str) -> bool:
    return user_id in accounts and accounts[user_id]["password"] == password

def tambah_workout(accounts: dict, user_id: str, jenis: str, durasi: int, kalori: int) -> dict:
    new_accounts = accounts.copy()
    user_data = new_accounts[user_id].copy()
    new_workouts = user_data["workouts"] + [{"jenis": jenis, "durasi": durasi, "kalori": kalori}]
    user_data["workouts"] = new_workouts
    new_accounts[user_id] = user_data
    return new_accounts

def lihat_workout(accounts: dict, user_id: str) -> list[str]:
    data = accounts[user_id]["workouts"]
    if not data:
        return ["Belum ada workout."]
    return [f"{i+1}. {w['jenis']} - {w['durasi']} menit - {w['kalori']} kalori" for i, w in enumerate(data)]

def update_workout(accounts: dict, user_id: str, idx: int, jenis: str, durasi: int, kalori: int) -> dict:
    new_accounts = accounts.copy()
    user_data = new_accounts[user_id].copy()
    workouts = user_data["workouts"][:]
    if 0 <= idx < len(workouts):
        workouts[idx] = {"jenis": jenis, "durasi": durasi, "kalori": kalori}
    user_data["workouts"] = workouts
    new_accounts[user_id] = user_data
    return new_accounts

def hapus_workout(accounts: dict, user_id: str, idx: int) -> dict:
    new_accounts = accounts.copy()
    user_data = new_accounts[user_id].copy()
    new_workouts = [w for i, w in enumerate(user_data["workouts"]) if i != idx]
    user_data["workouts"] = new_workouts
    new_accounts[user_id] = user_data
    return new_accounts

def total_kalori(accounts: dict, user_id: str) -> int:
    return sum(map(lambda w: w["kalori"], accounts[user_id]["workouts"]))

def main():
    accounts = {}

    print("=== SIMULASI PERSONAL WORKOUT TRACKER (Fungsional) ===")
    accounts = register(accounts, "qay", "123", "Ahmad", 20)
    accounts = register(accounts, "fitra", "456", "fitra", 22)
    print("\nLogin Ahmad:", login(accounts, "qay", "123"))
    print("Login gagal (Fitra, password salah):", login(accounts, "Fitra", "999"))
    accounts = tambah_workout(accounts, "qay", "Lari", 30, 200)
    accounts = tambah_workout(accounts, "qay", "Push-up", 10, 100)
    accounts = tambah_workout(accounts, "qay", "Renang", 60, 350)
    print("\nData Workout Ahmad:")
    for line in lihat_workout(accounts, "qay"):
        print(line)
    accounts = update_workout(accounts, "qay", 0, "Jogging", 25, 180)
    print("\nSetelah update:")
    for line in lihat_workout(accounts, "qay"):
        print(line)
    accounts = hapus_workout(accounts, "qay", 1)
    print("\nSetelah hapus satu workout:")
    for line in lihat_workout(accounts, "qay"):
        print(line)
    print("\nTotal Kalori yang dibakar:", total_kalori(accounts, "qay"), "kalori")
    print("\nCek data Fitra (tidak terpengaruh):", accounts["fitra"])

if __name__ == "__main__":
    main()
