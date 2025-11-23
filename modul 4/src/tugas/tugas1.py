from functools import reduce
from datetime import datetime, timedelta, date
from typing import Dict, Any, List, Tuple

Accounts = Dict[str, Any]
Workout = Dict[str, Any]

def add(a: int, b: int) -> int:
    return a + b

def parse_date(s: str) -> date:
    return datetime.strptime(s, "%Y-%m-%d").date()

def register(accounts: Accounts, user_id: str, password: str, nama: str, usia: int) -> Accounts:
    if user_id in accounts:
        return accounts
    new_accounts = accounts.copy()
    new_accounts[user_id] = {
        "password": password,
        "profile": {"nama": nama, "usia": usia},
        "workouts": []
    }
    return new_accounts

def login(accounts: Accounts, user_id: str, password: str) -> bool:
    return user_id in accounts and accounts[user_id]["password"] == password

def tambah_workout(accounts: Accounts, user_id: str, jenis: str, durasi: int, kalori: int,
    tanggal: str = None, otot: List[str] = None, sets: List[Tuple[int, int]] = None) -> Accounts:
    new_accounts = accounts.copy()
    user_data = new_accounts[user_id].copy()
    workout: Workout = {"jenis": jenis, "durasi": durasi, "kalori": kalori}
    if tanggal is not None:
        workout["tanggal"] = tanggal
    if otot is not None:
        workout["otot"] = list(otot)
    if sets is not None:
        workout["sets"] = list(sets)
    user_data["workouts"] = user_data["workouts"] + [workout]
    new_accounts[user_id] = user_data
    return new_accounts

def lihat_workout(accounts: Accounts, user_id: str) -> List[Workout]:
    return list(accounts[user_id]["workouts"])

def update_workout(accounts: Accounts, user_id: str, idx: int, **kwargs) -> Accounts:
    new_accounts = accounts.copy()
    user_data = new_accounts[user_id].copy()
    workouts = user_data["workouts"][:]
    if 0 <= idx < len(workouts):
        w = workouts[idx].copy()
        for k, v in kwargs.items():
            w[k] = v
        workouts[idx] = w
    user_data["workouts"] = workouts
    new_accounts[user_id] = user_data
    return new_accounts

def hapus_workout(accounts: Accounts, user_id: str, idx: int) -> Accounts:
    new_accounts = accounts.copy()
    user_data = new_accounts[user_id].copy()
    user_data["workouts"] = [w for i, w in enumerate(user_data["workouts"]) if i != idx]
    new_accounts[user_id] = user_data
    return new_accounts

def _ambil_kalori(w: Workout) -> int:
    return int(w.get("kalori", 0))

def _ambil_durasi(w: Workout) -> int:
    return int(w.get("durasi", 0))

def _punya_tag(tag: str):
    def _pred(w: Workout) -> bool:
        return tag in w.get("otot", [])
    return _pred

def _in_week(week_start: date):
    def _pred(w: Workout) -> bool:
        t = w.get("tanggal")
        if not t:
            return False
        d = parse_date(t)
        return 0 <= (d - week_start).days < 7
    return _pred

def total_kalori(accounts: Accounts, user_id: str) -> int:
    return reduce(add, map(_ambil_kalori, accounts[user_id]["workouts"]), 0)

def nama_workout_min_durasi(accounts: Accounts, user_id: str, min_dur: int) -> List[str]:
    return [w["jenis"] for w in accounts[user_id]["workouts"] if w.get("durasi", 0) >= min_dur]

def filter_by_tag(accounts: Accounts, user_id: str, tag: str) -> Tuple[Workout, ...]:
    return tuple(filter(_punya_tag(tag), accounts[user_id]["workouts"]))

def weekly_summary(accounts: Accounts, user_id: str, week_start_str: str) -> Dict[str, Any]:
    ws = parse_date(week_start_str)
    user_ws = tuple(filter(_in_week(ws), accounts[user_id]["workouts"]))
    total_kal = reduce(add, map(_ambil_kalori, user_ws), 0)
    total_dur = reduce(add, map(_ambil_durasi, user_ws), 0)
    days = [ws + timedelta(days=i) for i in range(7)]

    def on_day(d: date) -> List[Workout]:
        return [w for w in user_ws if w.get("tanggal") and parse_date(w["tanggal"]) == d]

    per_day_matrix = [[
        reduce(add, map(_ambil_kalori, on_day(d)), 0),
        reduce(add, map(_ambil_durasi,  on_day(d)), 0),
        len(on_day(d))
    ] for d in days]

    name_grid = [[w["jenis"] for w in on_day(d)] for d in days]

    return {
        "week_start": ws.isoformat(),
        "total_kalori": total_kal,
        "total_durasi": total_dur,
        "per_day_labels": [d.isoformat() for d in days],
        "per_day_matrix": per_day_matrix,
        "name_grid": name_grid
    }

def total_reps_recursive(sets_list: List[Tuple[int, int]]) -> int:
    if not sets_list:
        return 0
    head = sets_list[0]
    tail = sets_list[1:]
    reps, _ = head
    return int(reps) + total_reps_recursive(tail)

def _sum_reps_week_recursive(workouts: Tuple[Workout, ...]) -> int:
    if not workouts:
        return 0
    first, rest = workouts[0], workouts[1:]
    return total_reps_recursive(first.get("sets", [])) + _sum_reps_week_recursive(rest)

def week_total_reps_recursive(accounts: Accounts, user_id: str, week_start_str: str) -> int:
    ws = parse_date(week_start_str)
    workouts = tuple(filter(_in_week(ws), accounts[user_id]["workouts"]))
    return _sum_reps_week_recursive(workouts)

format_jenis = lambda w: w["jenis"]
format_kalori = lambda w: f"{w['kalori']} kcal"
ambil_otot = lambda w: w.get("otot", [])
processor_list = [format_jenis, format_kalori, ambil_otot]

filter_otot = lambda tag: (lambda w: tag in w.get("otot", []))
ambil_durasi = lambda w: w.get("durasi", 0)
total_durasi_lambda = lambda acc, uid: reduce(lambda a, b: a + b, map(ambil_durasi, acc[uid]["workouts"]), 0)

def buat_filter_durasi(min_dur):
    def pred(w):
        return w.get("durasi", 0) >= min_dur
    return pred

filter_min20 = buat_filter_durasi(20)

def log(func):
    def wrapper(*args, **kwargs):
        print(f"[LOG] Menjalankan {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

register_f = log(lambda acc, uid, pw, nama, usia:
    register(acc, uid, pw, nama, usia)
)

tambah_workout_f = log(lambda acc, uid, *args, **kwargs:
    tambah_workout(acc, uid, *args, **kwargs)
)

def test_modul4():
    acc = {}
    acc = register_f(acc, "qay", "123", "Ahmad", 20)
    acc = tambah_workout_f(acc, "qay", "Push Up", 20, 120, otot=["chest"])
    acc = tambah_workout_f(acc, "qay", "Run", 30, 250, otot=["cardio"])
    acc = tambah_workout_f(acc, "qay", "Squat", 40, 300, otot=["legs"])

    print("\n==============================")
    print("   First Class Function")
    print("==============================")

    for idx, w in enumerate(acc["qay"]["workouts"], 1):
        hasil = [f(w) for f in processor_list]
        print(f"Workout {idx}:")
        print(f"- Jenis  : {hasil[0]}")
        print(f"- Kalori : {hasil[1]}")
        print(f"- Otot   : {hasil[2]}\n")

    print("\n==============================")
    print("   Lambda + HOF (tag='legs')")
    print("==============================")

    legs = list(filter(filter_otot("legs"), acc["qay"]["workouts"]))
    print("Workout dengan otot 'legs':")
    for w in legs:
        print(f"- {w['jenis']} (durasi {w['durasi']} menit, {w['kalori']} kcal)")

    print("\n==============================")
    print("   Closure (durasi >= 20)")
    print("==============================")

    min20 = list(filter(filter_min20, acc["qay"]["workouts"]))
    print("Workout durasi >= 20 menit:")
    for w in min20:
        print(f"- {w['jenis']} ({w['durasi']} menit)")

    print("\n==============================")
    print("   Total Durasi (map + reduce)")
    print("==============================")

    total = total_durasi_lambda(acc, "qay")
    print(f"Total durasi seluruh workout: {total} menit")


test_modul4()
