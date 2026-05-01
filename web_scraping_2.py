import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "http://books.toscrape.com/"
yanit = requests.get(url)
soup = BeautifulSoup(yanit.content, "lxml")

kitaplar = soup.find_all("article", class_="product_pod")

# Boş listeler oluştur
basliklar = []
fiyatlar = []
stoklar = []
puanlar = []

# Her kitabın bilgilerini listelere ekle
for kitap in kitaplar:
    baslik = kitap.find("h3").find("a")["title"]
    fiyat = kitap.find("p", class_="price_color").text
    stok = kitap.find("p", class_="instock availability").text.strip()
    puan = kitap.find("p", class_="star-rating")["class"][1]
    
    basliklar.append(baslik)
    fiyatlar.append(fiyat)
    stoklar.append(stok)
    puanlar.append(puan)

# Pandas DataFrame oluştur
df = pd.DataFrame({
    "Kitap Adı": basliklar,
    "Fiyat": fiyatlar,
    "Stok Durumu": stoklar,
    "Puan": puanlar
})

# Excel'e kaydet
df.to_excel("kitaplar.xlsx", index=False)

print(f"✅ {len(df)} kitap Excel'e kaydedildi!")
print(df)