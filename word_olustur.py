from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

# Word belgesi oluştur
doc = Document()

# Başlık ekle
baslik = doc.add_heading("2024 Yılı Satış Raporu", 0)
baslik.alignment = WD_ALIGN_PARAGRAPH.CENTER

# Paragraf ekle
doc.add_paragraph(
    "Bu rapor 2024 yılının ilk çeyreğine ait satış verilerini içermektedir. "
    "Toplam 5 farklı ürün kategorisinde satış gerçekleştirilmiştir."
)

# Başlık ekle
doc.add_heading("Satış Verileri", 1)

# Tablo ekle
tablo = doc.add_table(rows=6, cols=4)
tablo.style = "Table Grid"

# Tablo başlıkları
basliklar = ["Ürün", "Satış Adedi", "Birim Fiyat", "Toplam Gelir"]
for i, baslik in enumerate(basliklar):
    tablo.rows[0].cells[i].text = baslik

# Tablo verileri
veriler = [
    ["Laptop", "5", "15,000 TL", "75,000 TL"],
    ["Telefon", "12", "8,000 TL", "96,000 TL"],
    ["Tablet", "8", "5,000 TL", "40,000 TL"],
    ["Kulaklık", "25", "500 TL", "12,500 TL"],
    ["Klavye", "15", "300 TL", "4,500 TL"],
]

for i, satir in enumerate(veriler):
    for j, deger in enumerate(satir):
        tablo.rows[i+1].cells[j].text = deger

# Sonuç notu ekle
doc.add_heading("Sonuç", 1)
doc.add_paragraph(
    "En yüksek gelir Telefon kategorisinden elde edilmiştir. "
    "Aksesuar kategorisi en yüksek satış adedine ulaşmıştır."
)

# Kaydet
doc.save("test_rapor.docx")
print("✅ Word belgesi oluşturuldu: test_rapor.docx")