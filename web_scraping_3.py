import requests
from bs4 import BeautifulSoup
import pandas as pd
import time  # Sunucuya çok hızlı istek atmamak için

# Tüm verileri tutacak listeler
tum_basliklar = []
tum_fiyatlar = []
tum_stoklar = []
tum_puanlar = []

# 50 sayfanın hepsini gez
for sayfa in range(1, 6):  # Önce 5 sayfa deneyelim
    
    # Her sayfanın URL'si farklı
    if sayfa == 1:
        url = "http://books.toscrape.com/"
    else:
        url = f"http://books.toscrape.com/catalogue/page-{sayfa}.html"
    
    print(f"📄 Sayfa {sayfa} işleniyor: {url}")
    
    yanit = requests.get(url)
    soup = BeautifulSoup(yanit.content, "lxml")
    kitaplar = soup.find_all("article", class_="product_pod")
    
    for kitap in kitaplar:
        baslik = kitap.find("h3").find("a")["title"]
        fiyat = kitap.find("p", class_="price_color").text
        stok = kitap.find("p", class_="instock availability").text.strip()
        puan = kitap.find("p", class_="star-rating")["class"][1]
        
        tum_basliklar.append(baslik)
        tum_fiyatlar.append(fiyat)
        tum_stoklar.append(stok)
        tum_puanlar.append(puan)
    
    # Sunucuya saygı — her sayfadan sonra 1 saniye bekle
    time.sleep(1)

# DataFrame oluştur ve kaydet
df = pd.DataFrame({
    "Kitap Adı": tum_basliklar,
    "Fiyat": tum_fiyatlar,
    "Stok Durumu": tum_stoklar,
    "Puan": tum_puanlar
})

df.to_excel("tum_kitaplar.xlsx", index=False)

print(f"\n✅ Toplam {len(df)} kitap Excel'e kaydedildi!")