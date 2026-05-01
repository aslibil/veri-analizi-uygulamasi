import pandas as pd

df = pd.read_excel("kirli_veri.xlsx")

print("=" * 50)
print("VERİ TANIMI")
print("=" * 50)

# Temel bilgiler
print(f"\n📊 Boyut: {df.shape[0]} satır, {df.shape[1]} sütun")

# Sütun tipleri
print("\n📋 Sütun Tipleri:")
print(df.dtypes)

# Eksik değerler
print("\n❌ Eksik Değerler:")
eksik = df.isnull().sum()
eksik_yuzde = (df.isnull().sum() / len(df)) * 100
eksik_rapor = pd.DataFrame({
    "Eksik Sayısı": eksik,
    "Eksik Yüzdesi": eksik_yuzde.round(2)
})
print(eksik_rapor)

# Tekrarlayan satırlar
print(f"\n🔁 Tekrarlayan Satır Sayısı: {df.duplicated().sum()}")

# Temel istatistikler
print("\n📈 İstatistikler:")
print(df.describe())

# İlk 10 satır
print("\n🔍 Ham Veri:")
print(df.to_string())