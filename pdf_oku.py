import pdfplumber
import pandas as pd

print("=" * 50)
print("PDF'DEN METİN OKUMA")
print("=" * 50)

# PDF'i aç
with pdfplumber.open("test_rapor.pdf") as pdf:
    
    # Kaç sayfa var?
    print(f"\n📄 Toplam sayfa sayısı: {len(pdf.pages)}")
    
    # Her sayfayı oku
    for i, sayfa in enumerate(pdf.pages):
        print(f"\n--- Sayfa {i+1} ---")
        
        # Metni çek
        metin = sayfa.extract_text()
        if metin:
            print(metin)
        
        # Tabloları çek
        tablolar = sayfa.extract_tables()
        if tablolar:
            print(f"\n📊 Bu sayfada {len(tablolar)} tablo bulundu")
            
            for j, tablo in enumerate(tablolar):
                print(f"\nTablo {j+1}:")
                
                # Tabloyu DataFrame'e dönüştür
                df = pd.DataFrame(tablo[1:], columns=tablo[0])
                print(df)
                
                # Excel'e kaydet
                df.to_excel(f"pdf_tablo_{j+1}.xlsx", index=False)
                print(f"✅ Tablo Excel'e kaydedildi: pdf_tablo_{j+1}.xlsx")