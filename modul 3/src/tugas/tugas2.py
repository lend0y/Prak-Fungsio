from functools import reduce
from typing import List, Dict, Tuple, Any

Transaksi = Dict[str, Any]
Dataset = Tuple[Transaksi, ...]

def add(a: int, b: int) -> int:
    return a + b

def fmt_rp(n: int) -> str:
    return f"Rp {n:,}".replace(",", ".")

def status_is(target: str):
    def pred(t: Transaksi) -> bool:
        return t.get("status") == target
    return pred

def filter_lunas(ds: Dataset) -> Dataset:
    return tuple(filter(status_is("Lunas"), ds))

def hitung_total(t: Transaksi) -> Transaksi:
    total = int(t["jumlah_item"]) * int(t["harga_per_item"])
    return {**t, "total_belanja": total}

def map_tambah_total(ds: Dataset) -> Dataset:
    return tuple(map(hitung_total, ds))

def ambil_total(t: Transaksi) -> int:
    return int(t.get("total_belanja", 0))

def total_pendapatan(ds: Dataset) -> int:
    return reduce(add, map(ambil_total, ds), 0)

def batal_list(ds: Dataset) -> List[Transaksi]:
    return [t for t in ds if t.get("status") == "Batal"]

def jumlah_item_rekursif(items: List[Transaksi]) -> int:
    if not items:
        return 0
    head, *tail = items
    return int(head.get("jumlah_item", 0)) + jumlah_item_rekursif(tail)

def table(headers: List[str], rows: List[List[Any]]) -> None:
    widths = [len(h) for h in headers]
    for r in rows:
        for idx, col in zip(range(len(r)), r):
            widths[idx] = max(widths[idx], len(str(col)))
    header_line = " | ".join(
        h.ljust(widths[idx]) for idx, h in zip(range(len(headers)), headers)
    )
    print(header_line)
    print("-" * len(header_line))
    for r in rows:
        print(" | ".join(
            str(col).ljust(widths[idx]) for idx, col in zip(range(len(r)), r)
        ))

def demo():
    transaksi: Dataset = (
        {"id":"T001","pelanggan":"Faizal","jumlah_item":5,"harga_per_item":20000,"status":"Lunas"},
        {"id":"T002","pelanggan":"Zaky","jumlah_item":2,"harga_per_item":15000,"status":"Belum Lunas"},
        {"id":"T003","pelanggan":"Maylani","jumlah_item":10,"harga_per_item":12000,"status":"Lunas"},
        {"id":"T004","pelanggan":"Hakim","jumlah_item":1,"harga_per_item":50000,"status":"Batal"},
        {"id":"T005","pelanggan":"Adit","jumlah_item":4,"harga_per_item":10000,"status":"Lunas"},
        {"id":"T006","pelanggan":"Dimas","jumlah_item":8,"harga_per_item":15000,"status":"Lunas"},
        {"id":"T007","pelanggan":"Hisyam","jumlah_item":3,"harga_per_item":25000,"status":"Belum Lunas"},
        {"id":"T008","pelanggan":"Krisna","jumlah_item":6,"harga_per_item":22000,"status":"Lunas"},
        {"id":"T009","pelanggan":"Ahyad","jumlah_item":12,"harga_per_item":11000,"status":"Lunas"},
        {"id":"T010","pelanggan":"Wempy","jumlah_item":5,"harga_per_item":30000,"status":"Batal"},
        {"id":"T011","pelanggan":"Nara","jumlah_item":7,"harga_per_item":17500,"status":"Belum Lunas"},
        {"id":"T012","pelanggan":"Fia","jumlah_item":9,"harga_per_item":20000,"status":"Lunas"},
        {"id":"T013","pelanggan":"Radam","jumlah_item":3,"harga_per_item":40000,"status":"Lunas"},
        {"id":"T014","pelanggan":"Rahma","jumlah_item":10,"harga_per_item":16000,"status":"Batal"},
        {"id":"T015","pelanggan":"Yusuf","jumlah_item":4,"harga_per_item":28000,"status":"Lunas"},
    )

    lunas = filter_lunas(transaksi)
    lunas_total = map_tambah_total(lunas)
    total = total_pendapatan(lunas_total)

    rows_lunas = [
        [t["id"], t["pelanggan"], t["jumlah_item"],
         fmt_rp(t["harga_per_item"]), fmt_rp(t["total_belanja"])]
        for t in lunas_total
    ]

    print("=" * 72)
    print("TRANSAKSI LUNAS (dengan total_belanja)".center(72))
    print("=" * 72)
    table(["ID","Pelanggan","Qty","Harga/Item","Total Belanja"], rows_lunas)
    print("-" * 72)
    print("Total Pendapatan :", fmt_rp(total))
    print("=" * 72)

    batal = batal_list(transaksi)
    jml_batal = jumlah_item_rekursif(batal)

    rows_batal = [
        [t["id"], t["pelanggan"], t["jumlah_item"], fmt_rp(t["harga_per_item"])]
        for t in batal
    ]

    print("TRANSAKSI DIBATALKAN".center(72))
    print("=" * 72)
    table(["ID","Pelanggan","Qty","Harga/Item"], rows_batal)
    print("-" * 72)
    print("Total Qty Batal :", jml_batal)
    print("=" * 72)

if __name__ == "__main__":
    demo()
