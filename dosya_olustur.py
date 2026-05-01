import pandas as pd

# Test Excel dosyası oluştur
satis_verisi = {
    "Tarih": ["2024-01-01", "2024-01-02", "2024-01-03", "2024-01-04", "2024-01-05"],
    "Ürün": ["Laptop", "Telefon", "Tablet", "Kulaklık", "Klavye"],
    "Kategori": ["Bilgisayar", "Telefon", "Tablet", "Aksesuar", "Aksesuar"],
    "Satış Adedi": [5, 12, 8, 25, 15],
    "Birim Fiyat": [15000, 8000, 5000, 500, 300],
    "Toplam Gelir": [75000, 96000, 40000, 12500, 4500]
}

df = pd.DataFrame(satis_verisi)

# Excel olarak kaydet
df.to_excel("test_satis.xlsx", index=False)

# CSV olarak kaydet
df.to_csv("test_satis.csv", index=False, encoding="utf-8-sig")

print("✅ Excel ve CSV dosyaları oluşturuldu!")
print(df)