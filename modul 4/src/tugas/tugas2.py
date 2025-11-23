data_ulasan = [
    {'id': 'R1', 'teks': 'PrODuk iNI SANGAT Bagus! kuALItasnya MANTAP.', 'rating': 5},
    {'id': 'R2', 'teks': 'Jelek sEKali, JANGAN beli. SANGAt MengECEWakan.', 'rating': 1},
    {'id': 'R3', 'teks': 'bIASA SAJA. Tidak aDa yaNG SpesIAL.', 'rating': 3},
    {'id': 'R4', 'teks': 'WOW LUAR biasa! AMAZING! 10/10', 'rating': 5},
    {'id': 'R5', 'teks': 'Bagus siH, TApi PACKINGnya jelek.', 'rating': 4},
    {'id': 'R6', 'teks': 'BaRAng seSUAI DESKrIPSI dan CEPAT sAMpai.', 'rating': 5},
    {'id': 'R7', 'teks': 'Murah tApi MURAHAN, Tidak ReKOMenDASi.', 'rating': 2},
]

def buat_pencari_keyword(keyword):
    key = keyword.lower()
    def cari(teks):
        return key in teks.lower()
    return cari

cari_bagus = buat_pencari_keyword("bagus")
cari_jelek = buat_pencari_keyword("jelek")

data_bersih = [d["teks"].lower() for d in data_ulasan]

sentimen_positif = list(filter(cari_bagus, data_bersih))
sentimen_negatif = list(filter(cari_jelek, data_bersih))

print("sentimen positif =", sentimen_positif)
print("sentimen negatif =", sentimen_negatif)

def sanitasi_teks(func):
    def wrapper(teks, *args, **kwargs):
        teks_bersih = teks.lower().strip()
        return func(teks_bersih, *args, **kwargs)
    return wrapper

@sanitasi_teks
def hitung_jumlah_kata(teks):
    print(f"DEBUG: Menghitung kata dari: '{teks}'")
    return len(teks.split())

print()
for d in data_ulasan:
    hasil = hitung_jumlah_kata(d["teks"])
    print("jumlah kata =", hasil)
