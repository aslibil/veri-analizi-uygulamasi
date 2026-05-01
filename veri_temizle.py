import pandas as pd
import numpy as np

# Kirli veriyi oku
df = pd.read_excel("kirli_veri.xlsx")

print("🔄 Veri temizleme başlıyor...\n")
print(f"Başlangıç: {df.shape[0]} satır, {df.shape[1]} sütun")

# ================================================
# ADIM 1: TEKRARLAYANları SİL
# ================================================
print("\n1️⃣ Tekrarlayan satırlar siliniyor...")
df = df.drop_duplicates()
print(f"   ✅ Kaldı: {df.shape[0]} satır")

# ================================================
# ADIM 2: SÜTUN İSİMLERİNİ TEMİZLE
# ================================================
print("\n2️⃣ Sütun isimleri temizleniyor...")
df.columns = df.columns.str.strip()         # Baştaki/sondaki boşlukları sil
df.columns = df.columns.str.lower()         # Küçük harfe çevir
df.columns = df.columns.str.replace(" ", "_")  # Boşlukları _ ile değiştir
print(f"   ✅ Sütunlar: {df.columns.tolist()}")

# ================================================
# ADIM 3: METİN SÜTUNLARINI TEMİZLE
# ================================================
print("\n3️⃣ Metin sütunları temizleniyor...")

# Ürün sütunu
df["ürün"] = df["ürün"].str.strip()        # Baştaki/sondaki boşlukları sil
df["ürün"] = df["ürün"].str.title()        # Her kelimenin baş harfi büyük

# Kategori sütunu
df["kategori"] = df["kategori"].str.strip()
df["kategori"] = df["kategori"].str.title()

print("   ✅ Metin sütunları temizlendi")

# ================================================
# ADIM 4: FİYAT SÜTUNUNU TEMİZLE
# ================================================
print("\n4️⃣ Fiyat sütunu temizleniyor...")

def fiyat_temizle(deger):
    if pd.isna(deger):
        return None
    # "TL", ".", "," karakterlerini temizle
    deger = str(deger)
    deger = deger.replace(" TL", "")
    deger = deger.replace("TL", "")
    deger = deger.replace(".", "")
    deger = deger.replace(",", "")
    deger = deger.strip()
    try:
        return float(deger)
    except:
        return None

df["fiyat"] = df["fiyat"].apply(fiyat_temizle)
print("   ✅ Fiyat sütunu sayıya dönüştürüldü")

# ================================================
# ADIM 5: MANTIKSIZları TEMİZLE
# ================================================
print("\n5️⃣ Mantıksız değerler temizleniyor...")

# Negatif satış adedi olamaz
df.loc[df["satış_adedi"] < 0, "satış_adedi"] = None
print("   ✅ Negatif satış adedin None yapıldı")

# 0-120 arasında olmayan yaş mantıksız
df.loc[df["müşteri_yaşı"] < 0, "müşteri_yaşı"] = None
df.loc[df["müşteri_yaşı"] > 120, "müşteri_yaşı"] = None
print("   ✅ Mantıksız yaş değerleri None yapıldı")

# ================================================
# ADIM 6: EKSİK DEĞERLERİ DOLDUR
# ================================================
print("\n6️⃣ Eksik değerler dolduruluyor...")

# Sayısal sütunları ortalama ile doldur
df["satış_adedi"] = df["satış_adedi"].fillna(df["satış_adedi"].median())
df["fiyat"] = df["fiyat"].fillna(df["fiyat"].median())
df["müşteri_yaşı"] = df["müşteri_yaşı"].fillna(df["müşteri_yaşı"].median())

# Metin sütunlarını "Bilinmiyor" ile doldur
df["ürün"] = df["ürün"].fillna("Bilinmiyor")
df["kategori"] = df["kategori"].fillna("Bilinmiyor")

# Tarih sütununu ileri doldur (bir önceki değeri kullan)
df["tarih"] = df["tarih"].ffill()

print("   ✅ Eksik değerler dolduruldu")

# ================================================
# ADIM 7: TARİH FORMATINI DÜZELİT
# ================================================
print("\n7️⃣ Tarih formatı düzeltiliyor...")

df["tarih"] = pd.to_datetime(df["tarih"], dayfirst=True, errors="coerce")
print("   ✅ Tarihler standart formata çevrildi")

# ================================================
# ADIM 8: YENİ SÜTUNLAR EKLE
# ================================================
print("\n8️⃣ Hesaplanmış sütunlar ekleniyor...")

# Toplam gelir hesapla
df["toplam_gelir"] = df["satış_adedi"] * df["fiyat"]

# Ay sütunu ekle
df["ay"] = df["tarih"].dt.month_name()

print("   ✅ Toplam gelir ve ay sütunları eklendi")

# ================================================
# SONUÇ
# ================================================
print("\n" + "=" * 50)
print("TEMİZLEME TAMAMLANDI!")
print("=" * 50)
print(f"\n✅ Final: {df.shape[0]} satır, {df.shape[1]} sütun")

# Kalan eksik değer var mı?
print(f"\n❌ Kalan eksik değer sayısı: {df.isnull().sum().sum()}")

print("\n📊 Temiz Veri:")
print(df.to_string())

# Temiz veriyi kaydet
df.to_excel("temiz_veri.xlsx", index=False)
print("\n✅ Temiz veri kaydedildi: temiz_veri.xlsx")