# Ahmad Qayyim - 286
try:
    x = int("123")    # string valid, bisa dikonversi
    y = 10 / 2        # pembagi bukan nol, valid
    print("Hasil:", x + y)
except Exception as e:
    print("Terjadi error:", e)
