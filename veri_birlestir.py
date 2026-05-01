import pandas as pd
import pdfplumber
from docx import Document

print("🔄 Tüm kaynaklardan veri toplanıyor...\n")

# 1. Excel'den oku
df_excel = pd.read_excel("test_satis.xlsx")
print(f"✅ Excel'den {len(df_excel)} satır okundu")

# 2. CSV'den oku
df_csv = pd.read_csv("test_satis.csv", encoding="utf-8-sig")
print(f"✅ CSV'den {len(df_csv)} satır okundu")

# 3. PDF'den tablo oku
with pdfplumber.open("test_rapor.pdf") as pdf:
    for sayfa in pdf.pages:
        tablolar = sayfa.extract_tables()
        if tablolar:
            df_pdf = pd.DataFrame(tablolar[0][1:], columns=tablolar[0][0])
            print(f"✅ PDF'den {len(df_pdf)} satır okundu")

# 4. Word'den metin oku
doc = Document("test_rapor.docx")
word_metin = "\n".join([p.text for p in doc.paragraphs if p.text.strip()])
print(f"✅ Word'den metin okundu ({len(word_metin)} karakter)")

print("\n✅ Tüm kaynaklar başarıyla okundu!")
print("\n📊 Excel verisi:")
print(df_excel)