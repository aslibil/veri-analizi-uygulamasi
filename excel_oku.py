import pandas as pd

# ===== EXCEL OKUMA =====
print("=" * 50)
print("EXCEL DOSYASI OKUMA")
print("=" * 50)

# Excel dosyasını oku
df = pd.read_excel("test_satis.xlsx")

# Temel bilgiler
print(f"\n📊 Satır sayısı: {df.shape[0]}")
print(f"📊 Sütun sayısı: {df.shape[1]}")
print(f"\n📋 Sütunlar: {df.columns.tolist()}")

# İlk 3 satırı göster
print("\n🔍 İlk 3 satır:")
print(df.head(3))

# Temel istatistikler
print("\n📈 İstatistikler:")
print(df.describe())

# Belirli sütunu oku
print("\n💰 Tüm fiyatlar:")
print(df["Birim Fiyat"])

# Filtreleme — sadece aksesuarları göster
print("\n🎧 Sadece Aksesuarlar:")
aksesuarlar = df[df["Kategori"] == "Aksesuar"]
print(aksesuarlar)

# Toplam gelir
print(f"\n💵 Toplam Gelir: {df['Toplam Gelir'].sum():,} TL")

# Kategoriye göre grupla
print("\n📦 Kategoriye Göre Toplam Gelir:")
kategori_gelir = df.groupby("Kategori")["Toplam Gelir"].sum()
print(kategori_gelir)
# ===== CSV OKUMA =====
print("\n" + "=" * 50)
print("CSV DOSYASI OKUMA")
print("=" * 50)

# CSV dosyasını oku
df_csv = pd.read_csv("test_satis.csv", encoding="utf-8-sig")

print(f"\n📊 CSV'den {len(df_csv)} satır okundu")
print(df_csv)