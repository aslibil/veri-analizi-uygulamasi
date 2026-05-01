import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

df = pd.read_excel("temiz_veri.xlsx")

# GRAFİK 1: Bar
kategori_gelir = df.groupby("kategori")["toplam_gelir"].sum().reset_index()
fig1 = px.bar(
    kategori_gelir,
    x="kategori",
    y="toplam_gelir",
    title="Kategoriye Gore Toplam Gelir",
    color="kategori",
    text="toplam_gelir",
    color_discrete_sequence=px.colors.qualitative.Set2
)
fig1.update_traces(texttemplate="%{text:,.0f} TL", textposition="outside")
fig1.write_html("grafik_bar.html")
print("✅ Bar grafik kaydedildi: grafik_bar.html")

# GRAFİK 2: Pasta
fig2 = px.pie(
    kategori_gelir,
    values="toplam_gelir",
    names="kategori",
    title="Gelir Dagilimi",
    color_discrete_sequence=px.colors.qualitative.Pastel
)
fig2.write_html("grafik_pasta.html")
print("✅ Pasta grafik kaydedildi: grafik_pasta.html")

# GRAFİK 3: Scatter
fig3 = px.scatter(
    df,
    x="satış_adedi",
    y="toplam_gelir",
    color="kategori",
    size="fiyat",
    hover_data=["ürün"],
    title="Satis Adedi vs Toplam Gelir",
    labels={
        "satış_adedi": "Satis Adedi",
        "toplam_gelir": "Toplam Gelir (TL)",
        "kategori": "Kategori"
    }
)
fig3.write_html("grafik_scatter.html")
print("✅ Scatter grafik kaydedildi: grafik_scatter.html")

# GRAFİK 4: Dashboard
fig4 = make_subplots(
    rows=2, cols=2,
    subplot_titles=[
        "Kategoriye Gore Gelir",
        "Urune Gore Satis",
        "Fiyat Dagilimi",
        "Satis vs Gelir"
    ]
)

kategori_gelir2 = df.groupby("kategori")["toplam_gelir"].sum()
fig4.add_trace(
    go.Bar(x=kategori_gelir2.index, y=kategori_gelir2.values, name="Gelir"),
    row=1, col=1
)

urun_satis = df.groupby("ürün")["satış_adedi"].sum()
fig4.add_trace(
    go.Bar(x=urun_satis.values, y=urun_satis.index,
           orientation="h", name="Satis"),
    row=1, col=2
)

fig4.add_trace(
    go.Histogram(x=df["fiyat"].dropna(), name="Fiyat", nbinsx=10),
    row=2, col=1
)

fig4.add_trace(
    go.Scatter(x=df["satış_adedi"], y=df["toplam_gelir"],
               mode="markers", name="Satis vs Gelir"),
    row=2, col=2
)

fig4.update_layout(
    title_text="Satis Analizi Dashboard",
    height=700,
    showlegend=False
)

fig4.write_html("dashboard.html")
print("✅ Dashboard kaydedildi: dashboard.html")
print("\n🌐 HTML dosyalarini tarayicida acarak interaktif grafikleri gorebilirsin!")