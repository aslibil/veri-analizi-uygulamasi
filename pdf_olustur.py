from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

# PDF oluştur
doc = SimpleDocTemplate("test_rapor.pdf", pagesize=A4)
elements = []
styles = getSampleStyleSheet()

# Başlık ekle
baslik = Paragraph("2024 Yılı Satış Raporu", styles["Title"])
elements.append(baslik)

# Boşluk
elements.append(Paragraph("<br/><br/>", styles["Normal"]))

# Metin ekle
metin = Paragraph(
    "Bu rapor 2024 yılının ilk çeyreğine ait satış verilerini içermektedir. "
    "Toplam 5 farklı ürün kategorisinde satış gerçekleştirilmiştir. "
    "En yüksek gelir Telefon kategorisinden elde edilmiştir.",
    styles["Normal"]
)
elements.append(metin)

# Boşluk
elements.append(Paragraph("<br/><br/>", styles["Normal"]))

# Tablo verisi
tablo_verisi = [
    ["Ürün", "Satış Adedi", "Birim Fiyat", "Toplam Gelir"],
    ["Laptop", "5", "15,000 TL", "75,000 TL"],
    ["Telefon", "12", "8,000 TL", "96,000 TL"],
    ["Tablet", "8", "5,000 TL", "40,000 TL"],
    ["Kulaklık", "25", "500 TL", "12,500 TL"],
    ["Klavye", "15", "300 TL", "4,500 TL"],
    ["TOPLAM", "", "", "228,000 TL"],
]

# Tablo oluştur
tablo = Table(tablo_verisi)
tablo.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.grey),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
    ("ALIGN", (0, 0), (-1, -1), "CENTER"),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ("GRID", (0, 0), (-1, -1), 1, colors.black),
    ("BACKGROUND", (0, -1), (-1, -1), colors.lightgrey),
]))

elements.append(tablo)
doc.build(elements)
print("✅ PDF raporu oluşturuldu: test_rapor.pdf")