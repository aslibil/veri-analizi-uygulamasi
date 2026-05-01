import pandas as pd
import numpy as np

# Kasıtlı olarak kirli veri oluşturuyoruz
veri = {
    "Tarih": [
        "2024-01-01", "2024/01/02", "03-01-2024",  # Farklı tarih formatları
        "2024-01-04", "2024-01-05", "2024-01-05",  # Tekrarlayan satır
        "2024-01-07", None, "2024-01-09", "2024-01-10"  # Eksik değer
    ],
    "Ürün": [
        "Laptop", "laptop", "LAPTOP",              # Büyük/küçük harf sorunu
        "Telefon ", " Tablet", "Telefon",           # Boşluk sorunu
        "Kulaklık", "Klavye", None, "Mouse"         # Eksik değer
    ],
    "Kategori": [
        "Bilgisayar", "bilgisayar", "Bilgisayar",
        "Telefon", "Tablet", "Telefon",
        "Aksesuar", "Aksesuar", "Aksesuar", None    # Eksik değer
    ],
    "Satış Adedi": [
        5, 12, 8,
        25, 15, 15,                                 # Tekrarlayan satır
        -3, 20, None, 8                             # Negatif değer ve eksik
    ],
    "Fiyat": [
        "15,000 TL", "8000", "5.000",              # Farklı para formatları
        "500 TL", "300", "300",
        "250 TL", "1200", None, "800 TL"           # Eksik değer
    ],
    "Müşteri Yaşı": [
        25, 30, 150,                                # Mantıksız değer (150 yaş)
        28, 35, 35,
        -5, 42, 38, None                            # Negatif yaş
    ]
}

df = pd.DataFrame(veri)
df.to_excel("kirli_veri.xlsx", index=False)
print("✅ Kirli veri oluşturuldu!")
print(df)