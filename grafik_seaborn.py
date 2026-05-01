import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
import seaborn as sns
matplotlib.use('Agg')

sns.set_theme(style="whitegrid", palette="husl")

df = pd.read_excel("temiz_veri.xlsx")

fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Satis Analizi - Seaborn", fontsize=16, fontweight="bold")

# GRAFİK 1: Kategoriye Gore Gelir
ax1 = axes[0, 0]
kategori_gelir = df.groupby("kategori")["toplam_gelir"].sum().reset_index()
sns.barplot(data=kategori_gelir, x="kategori", y="toplam_gelir", ax=ax1)
ax1.set_title("Kategoriye Gore Toplam Gelir")
ax1.set_xlabel("Kategori")
ax1.set_ylabel("Gelir (TL)")

# GRAFİK 2: Korelasyon Isi Haritasi
ax2 = axes[0, 1]
korelasyon = df[["satış_adedi", "fiyat", "toplam_gelir", "müşteri_yaşı"]].corr()
sns.heatmap(korelasyon, annot=True, fmt=".2f", cmap="coolwarm", ax=ax2)
ax2.set_title("Korelasyon Isi Haritasi")

# GRAFİK 3: Fiyat Dagilimi
ax3 = axes[1, 0]
sns.boxplot(data=df, x="kategori", y="fiyat", ax=ax3)
ax3.set_title("Kategoriye Gore Fiyat Dagilimi")
ax3.set_xlabel("Kategori")
ax3.set_ylabel("Fiyat (TL)")

# GRAFİK 4: Satis Dagilimi
ax4 = axes[1, 1]
sns.violinplot(data=df, x="kategori", y="satış_adedi", ax=ax4)
ax4.set_title("Kategoriye Gore Satis Dagilimi")
ax4.set_xlabel("Kategori")
ax4.set_ylabel("Satis Adedi")

plt.tight_layout()
plt.savefig("seaborn_grafik.png", dpi=150, bbox_inches="tight")
print("✅ Grafik kaydedildi: seaborn_grafik.png")