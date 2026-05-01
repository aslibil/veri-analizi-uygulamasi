import pandas as pd

# Her iki veriyi de oku
kirli = pd.read_excel("kirli_veri.xlsx")
temiz = pd.read_excel("temiz_veri.xlsx")

print("=" * 50)
print("TEMİZLEME RAPORU")
print("=" * 50)

print(f"\n📊 Başlangıç satır sayısı : {len(kirli)}")
print(f"📊 Final satır sayısı     : {len(temiz)}")
print(f"🗑️  Silinen satır sayısı   : {len(kirli) - len(temiz)}")

print(f"\n📋 Başlangıç sütun sayısı : {len(kirli.columns)}")
print(f"📋 Final sütun sayısı     : {len(temiz.columns)}")
print(f"➕ Eklenen sütun sayısı   : {len(temiz.columns) - len(kirli.columns)}")

print(f"\n❌ Başlangıç eksik değer  : {kirli.isnull().sum().sum()}")
print(f"✅ Final eksik değer      : {temiz.isnull().sum().sum()}")

print("\n📈 Temiz Verinin İstatistikleri:")
print(temiz.describe())