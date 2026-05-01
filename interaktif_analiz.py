import pandas as pd
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Veriyi oku
df = pd.read_excel("temiz_veri.xlsx")

# Veri özetini hazırla
veri_ozeti = f"""
VERİ ÖZETİ:
- Toplam kayıt: {len(df)}
- Sütunlar: {df.columns.tolist()}

İSTATİSTİKLER:
{df.describe().to_string()}

KATEGORİ ANALİZİ:
{df.groupby('kategori').agg({'satış_adedi': 'sum', 'toplam_gelir': 'sum'}).to_string()}

ÜRÜN ANALİZİ:
{df.groupby('ürün').agg({'satış_adedi': 'sum', 'toplam_gelir': 'sum'}).to_string()}
"""

# Konuşma geçmişi — sistem mesajı ile başlat
konusma_gecmisi = [
    {
        "role": "system",
        "content": f"""Sen deneyimli bir veri analistisin.
        Aşağıdaki veri özetini analiz ederek kullanıcının sorularını 
        Türkçe, net ve uygulanabilir şekilde cevaplıyorsun.
        
        {veri_ozeti}"""
    }
]

print("=" * 50)
print("🤖 VERİ ANALİZ ASISTANI")
print("=" * 50)
print("Veriniz yüklendi! İstediğiniz soruyu sorabilirsiniz.")
print("Çıkmak için 'quit' yazın.\n")

while True:
    soru = input("❓ Sorunuz: ").strip()
    
    if soru.lower() in ["quit", "exit", "çıkış", "çık"]:
        print("👋 Görüşmek üzere!")
        break
    
    if not soru:
        continue
    
    # Soruyu geçmişe ekle
    konusma_gecmisi.append({
        "role": "user",
        "content": soru
    })
    
    # GPT'den cevap al
    cevap = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=konusma_gecmisi
    )
    
    asistan_cevabi = cevap.choices[0].message.content
    
    # Cevabı geçmişe ekle
    konusma_gecmisi.append({
        "role": "assistant",
        "content": asistan_cevabi
    })
    
    print(f"\n🤖 Asistan: {asistan_cevabi}\n")
    print("-" * 50)