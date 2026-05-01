import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')  # Dosyaya kaydetmek için

# Türkçe karakter desteği
plt.rcParams['font.family'] = 'DejaVu Sans'

# Veriyi oku
df = pd.read_excel("temiz_veri.xlsx")

# Figür boyutunu ayarla
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Satış Analizi Dashboard", fontsize=16, fontweight="bold")

# ================================================
# GRAFİK 1: Kategoriye Göre Toplam Gelir (Bar)
# ================================================
ax1 = axes[0, 0]
kategori_gelir = df.groupby("kategori")["toplam_gelir"].sum()
bars = ax1.bar(kategori_gelir.index, kategori_gelir.values, 
               color=["#2196F3", "#4CAF50", "#FF9800", "#E91E63"])
ax1.set_title("Kategoriye Gore Toplam Gelir")
ax1.set_xlabel("Kategori")
ax1.set_ylabel("Gelir (TL)")

# Bar üzerine değer yaz
for bar in bars:
    height = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2., height,
             f'{height:,.0f}', ha='center', va='bottom', fontsize=9)

# ================================================
# GRAFİK 2: Ürüne Göre Satış Adedi (Yatay Bar)
# ================================================
ax2 = axes[0, 1]
urun_satis = df.groupby("ürün")["satış_adedi"].sum().sort_values()
ax2.barh(urun_satis.index, urun_satis.values, color="#9C27B0")
ax2.set_title("Urune Gore Satis Adedi")
ax2.set_xlabel("Satis Adedi")

# ================================================
# GRAFİK 3: Fiyat Dağılımı (Histogram)
# ================================================
ax3 = axes[1, 0]
ax3.hist(df["fiyat"].dropna(), bins=10, color="#00BCD4", edgecolor="white")
ax3.set_title("Fiyat Dagilimi")
ax3.set_xlabel("Fiyat (TL)")
ax3.set_ylabel("Frekans")

# ================================================
# GRAFİK 4: Satış Adedi vs Gelir (Scatter)
# ================================================
ax4 = axes[1, 1]
ax4.scatter(df["satış_adedi"], df["toplam_gelir"], 
            color="#FF5722", alpha=0.6, s=100)
ax4.set_title("Satis Adedi vs Toplam Gelir")
ax4.set_xlabel("Satis Adedi")
ax4.set_ylabel("Toplam Gelir (TL)")

# Grafikleri kaydet
plt.tight_layout()
plt.savefig("matplotlib_grafik.png", dpi=150, bbox_inches="tight")
print("✅ Grafik kaydedildi: matplotlib_grafik.png")