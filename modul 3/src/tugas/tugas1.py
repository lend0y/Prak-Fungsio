from functools import reduce
from datetime import datetime, timedelta, date
from typing import Dict, Any, List, Tuple

Accounts = Dict[str, Any]
Workout = Dict[str, Any]

# ---------- Util ----------
def add(a: int, b: int) -> int:
    return a + b

def parse_date(s: str) -> date:
    return datetime.strptime(s, "%Y-%m-%d").date()

# ---------- Core CRUD (pure) ----------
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

# ---------- Mapper/Predicate bernama (tanpa lambda) ----------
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

# ---------- Fitur Modul 3 ----------
# map + reduce
def total_kalori(accounts: Accounts, user_id: str) -> int:
    return reduce(add, map(_ambil_kalori, accounts[user_id]["workouts"]), 0)

# list comprehension
def nama_workout_min_durasi(accounts: Accounts, user_id: str, min_dur: int) -> List[str]:
    return [w["jenis"] for w in accounts[user_id]["workouts"] if w.get("durasi", 0) >= min_dur]

# filter
def filter_by_tag(accounts: Accounts, user_id: str, tag: str) -> Tuple[Workout, ...]:
    return tuple(filter(_punya_tag(tag), accounts[user_id]["workouts"]))

# nested list + map + reduce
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
    ] for d in days]  # <- nested list (7 baris x 3 kolom)

    name_grid = [[w["jenis"] for w in on_day(d)] for d in days]  # <- nested list (7 list nama)

    return {
        "week_start": ws.isoformat(),
        "total_kalori": total_kal,
        "total_durasi": total_dur,
        "per_day_labels": [d.isoformat() for d in days],
        "per_day_matrix": per_day_matrix,
        "name_grid": name_grid
    }

# rekursif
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

# ---------- Demo minimal (tanpa dekorasi) ----------
def demo():
    accounts: Accounts = {}
    accounts = register(accounts, "qay", "123", "Ahmad", 20)
    accounts = tambah_workout(accounts, "qay", "Push Up", 20, 120, tanggal="2025-10-20", otot=["chest","triceps"], sets=[(15,0),(15,0),(12,0)])
    accounts = tambah_workout(accounts, "qay", "Back Squat", 40, 480, tanggal="2025-10-22", otot=["legs","core"], sets=[(10,60),(10,60),(8,60)])
    accounts = tambah_workout(accounts, "qay", "Run (30m)", 30, 250, tanggal="2025-10-23", otot=["cardio"], sets=[(1,0)])

    print("PERSONAL WORKOUT TRACKER — MODUL 3")
    print("Pengguna:", accounts["qay"]["profile"]["nama"])
    print()

    print("Data Workout:")
    for i, w in enumerate(lihat_workout(accounts, "qay"), 1):
        print(f"{i}. {w.get('tanggal','-')} | {w.get('jenis','-')} | {w.get('durasi',0)} mnt | {w.get('kalori',0)} kcal | tags={w.get('otot',[])} | sets={w.get('sets',[])}")
    print()

    print("Transformasi Fungsional:")
    print(" - List Comprehension (durasi ≥ 30):", ", ".join(nama_workout_min_durasi(accounts, "qay", 30)) or "-")
    print(" - Filter by Tag 'legs'            :", ", ".join([w['jenis'] for w in filter_by_tag(accounts, 'qay', 'legs')]) or "-")
    print(" - Total Kalori (map+reduce)       :", total_kalori(accounts, "qay"), "kcal")
    print()

    print("Ringkasan Mingguan (week start 2025-10-20):")
    summary = weekly_summary(accounts, "qay", "2025-10-20")
    print(" - Total Kalori :", summary["total_kalori"], "kcal")
    print(" - Total Durasi :", summary["total_durasi"], "mnt")
    print(" - Per Hari:")
    for label, row, names in zip(summary["per_day_labels"], summary["per_day_matrix"], summary["name_grid"]):
        kal, dur, sesi = row
        print(f"   {label} | kal:{kal} | dur:{dur} mnt | sesi:{sesi} | {', '.join(names) if names else '-'}")
    print()

    print("Total Reps (rekursif/minggu):", week_total_reps_recursive(accounts, "qay", "2025-10-20"))

if __name__ == "__main__":
    demo()
        