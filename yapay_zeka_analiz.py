import pandas as pd
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Veriyi oku
df = pd.read_excel("temiz_veri.xlsx")

def veriyi_ozetle(df):
    ozet = f"""
VERİ ÖZETİ:
- Toplam kayıt sayısı: {len(df)}
- Sütunlar: {df.columns.tolist()}

GENEL İSTATİSTİKLER:
{df.describe().to_string()}

KATEGORİYE GÖRE SATIŞLAR:
{df.groupby('kategori')['satış_adedi'].sum().to_string()}

KATEGORİYE GÖRE GELİR:
{df.groupby('kategori')['toplam_gelir'].sum().to_string()}

EN ÇOK SATAN ÜRÜNLER:
{df.groupby('ürün')['satış_adedi'].sum().sort_values(ascending=False).to_string()}

TOPLAM GELİR: {df['toplam_gelir'].sum():,.0f} TL
ORTALAMA SİPARİŞ DEĞERİ: {df['toplam_gelir'].mean():,.0f} TL
    """
    return ozet

def gpt_analiz(soru, veri_ozeti):
    cevap = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": """Sen deneyimli bir veri analistisin. 
                Sana verilen veri özetini analiz ederek Türkçe, 
                anlaşılır ve uygulanabilir içgörüler sunuyorsun.
                Cevaplarını maddeler halinde ve net bir şekilde ver."""
            },
            {
                "role": "user",
                "content": f"Veri özeti:\n{veri_ozeti}\n\nSorum: {soru}"
            }
        ]
    )
    return cevap.choices[0].message.content

# Veri özetini oluştur
veri_ozeti = veriyi_ozetle(df)

print("=" * 50)
print("🤖 YAPAY ZEKA VERİ ANALİZİ")
print("=" * 50)

sorular = [
    "Bu verideki en önemli 3 içgörü ve iş önerisi nedir?",
    "Hangi kategori en karlı ve neden? Ne yapılmalı?",
    "Satışları artırmak için ne önerirsin?"
]

for i, soru in enumerate(sorular, 1):
    print(f"\n{'=' * 50}")
    print(f"❓ SORU {i}: {soru}")
    print("=" * 50)
    cevap = gpt_analiz(soru, veri_ozeti)
    print(f"\n🤖 GPT'nin Analizi:\n{cevap}")
    print()