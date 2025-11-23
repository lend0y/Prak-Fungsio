#data karyawan
karyawan = [
    {'nama': 'Zaky', 'gaji': 500000, 'bonus': 1000000, 'status_aktif': True},
    {'nama': 'Fitra', 'gaji': 450000, 'bonus': None, 'status_aktif': True},
    {'nama': 'Fia', 'gaji': 520000, 'bonus': 50000, 'status_aktif': True},
    {'nama': 'Adit', 'gaji': 600000, 'bonus': 100000, 'status_aktif': False},
    {'nama': 'Faizal', 'gaji': 400000, 'bonus': 70000, 'status_aktif': True},
    {'nama': 'Radan', 'gaji': 550000, 'bonus': 'tidak ada', 'status_aktif': True},
    {'nama': 'Wempy', 'gaji': 480000, 'bonus': 60000, 'status_aktif': True},
    {'nama': 'Alfi', 'gaji': 500000, 'bonus': 80000, 'status_aktif': False},
    {'nama': 'Hakim', 'gaji': 520000, 'bonus': 100000, 'status_aktif': True},
    {'nama': 'Rama', 'gaji': None, 'bonus': 75000, 'status_aktif': True}
]

#fungsi generator karyawan aktif
def karyawan_aktif(data):
    for d in data:
        if d["status_aktif"]:
            yield d

#generator expression data tidak valid
invalid_data = (
    d["nama"]
    for d in karyawan
    if not isinstance(d["gaji"], int) or not isinstance(d["bonus"], int)
)

#generator kontribusi karyawan aktif dan valid
def kontribusi_karyawan(data):
    valid = [
        d for d in data
        if d["status_aktif"]
        and isinstance(d["gaji"], int)
        and isinstance(d["bonus"], int)
    ]

    total_kompensasi = sum(d["gaji"] + d["bonus"] for d in valid)

    for d in valid:
        kompensasi = d["gaji"] + d["bonus"]
        kontribusi = (kompensasi / total_kompensasi) * 100
        yield {
            "nama": d["nama"],
            "kompensasi": kompensasi,
            "kontribusi": f"{kontribusi:.2f}%"
        }

#demo tanpa for
if __name__ == "__main__":
    print("=== 1️⃣ Karyawan Aktif ===")
    gen1 = karyawan_aktif(karyawan)
    while True:
        try:
            print(next(gen1))
        except StopIteration:
            print("Iterator karyawan aktif selesai.\n")
            break

    print("=== 2️⃣ Karyawan dengan Data Tidak Valid ===")
    gen2 = invalid_data
    while True:
        try:
            print(next(gen2))
        except StopIteration:
            print("Iterator data tidak valid selesai.\n")
            break

    print("=== 3️⃣ Kontribusi Karyawan Aktif & Valid ===")
    gen3 = kontribusi_karyawan(karyawan)
    while True:
        try:
            print(next(gen3))
        except StopIteration:
            print("Iterator kontribusi selesai.\n")
            break
