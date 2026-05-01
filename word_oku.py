from docx import Document
import pandas as pd

print("=" * 50)
print("WORD DOSYASINDAN VERİ OKUMA")
print("=" * 50)

# Word belgesini aç
doc = Document("test_rapor.docx")

# ===== METİNLERİ OKU =====
print("\n📝 Tüm Metinler:")
print("-" * 30)
for paragraf in doc.paragraphs:
    if paragraf.text.strip():  # Boş satırları atla
        print(f"[{paragraf.style.name}] {paragraf.text}")

# ===== TABLOLARI OKU =====
print(f"\n📊 Belgede {len(doc.tables)} tablo bulundu")

for i, tablo in enumerate(doc.tables):
    print(f"\n--- Tablo {i+1} ---")
    
    tablo_verisi = []
    for satir in tablo.rows:
        satir_verisi = [hucre.text for hucre in satir.cells]
        tablo_verisi.append(satir_verisi)
    
    # İlk satır başlık
    df = pd.DataFrame(tablo_verisi[1:], columns=tablo_verisi[0])
    print(df)
    
    # Excel'e kaydet
    df.to_excel(f"word_tablo_{i+1}.xlsx", index=False)
    print(f"✅ Tablo Excel'e kaydedildi: word_tablo_{i+1}.xlsx")

# ===== SADECE METİNLERİ TOPLA =====
print("\n📄 Tüm metni tek parça olarak al:")
tam_metin = "\n".join([p.text for p in doc.paragraphs if p.text.strip()])
print(tam_metin)