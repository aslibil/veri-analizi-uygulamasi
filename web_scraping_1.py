import requests
from bs4 import BeautifulSoup

# ADIM 1: Web sitesine istek gönder
url = "http://books.toscrape.com/"
yanit = requests.get(url)

# Bağlantı başarılı mı kontrol et
print(f"Bağlantı durumu: {yanit.status_code}")
# 200 = Başarılı, 404 = Bulunamadı, 403 = Erişim engellendi

# ADIM 2: HTML'yi BeautifulSoup ile işle
soup = BeautifulSoup(yanit.content, "lxml")

# ADIM 3: Tüm kitap isimlerini bul
kitaplar = soup.find_all("article", class_="product_pod")

print(f"\nBu sayfada {len(kitaplar)} kitap var\n")

# ADIM 4: Her kitabın bilgilerini çek
for kitap in kitaplar:
    
    # Kitap adı
    baslik = kitap.find("h3").find("a")["title"]
    
    # Fiyat
    fiyat = kitap.find("p", class_="price_color").text
    
    # Stok durumu
    stok = kitap.find("p", class_="instock availability").text.strip()
    
    # Puan (yıldız sayısı)
    puan = kitap.find("p", class_="star-rating")["class"][1]
    
    print(f"📚 {baslik}")
    print(f"   💰 Fiyat: {fiyat}")
    print(f"   📦 Stok: {stok}")
    print(f"   ⭐ Puan: {puan}")
    print("-" * 50)