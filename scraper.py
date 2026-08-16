import requests
from bs4 import BeautifulSoup
import csv
import time

BASE_URL = "http://books.toscrape.com/catalogue/page-{}.html"
CSV_FILE = "books_scraped.csv"

def scrape_all_books():
    all_books_data = []
    
    # Sitede 50 sayfa var; test için ilk 5 sayfayı çekelim (istek sayısını artırabilirsin)
    total_pages = 5
    
    print(f"Veri toplama başladı. Toplam {total_pages} sayfa taranacak...\n")

    for page_num in range(1, total_pages + 1):
        url = BASE_URL.format(page_num)
        print(f"[{page_num}/{total_pages}] Sayfa çekiliyor: {url}")
        
        response = requests.get(url)
        if response.status_code != 200:
            print(f"Sayfa {page_num} yüklenemedi, atlanıyor.")
            continue

        response.encoding = "utf-8"
        soup = BeautifulSoup(response.text, "html.parser")
        books = soup.find_all("article", class_="product_pod")

        for book in books:
            # 1. Başlık
            title = book.h3.a["title"]

            # 2. Fiyat (Sembol temizleme: £25.50 -> 25.50)
            raw_price = book.find("p", class_="price_color").text
            price = raw_price.replace("Â", "").replace("£", "").strip()

            # 3. Stok
            availability = book.find("p", class_="instock availability").text.strip()

            # 4. Yıldız / Derecelendirme (Örn: class="star-rating Three")
            star_tag = book.find("p", class_="star-rating")
            star_classes = star_tag.get("class", [])
            # 'star-rating' dışındaki ikinci sınıf yıldız adıdır ('Three', 'Four' vb.)
            rating = star_classes[1] if len(star_classes) > 1 else "Unknown"

            all_books_data.append({
                "title": title,
                "price": price,
                "rating": rating,
                "availability": availability
            })

        # Sunucuya yük bindirmemek için sayfa aralarında kısa bir bekleme (etik scraping kuralı)
        time.sleep(0.5)

    return all_books_data

def save_to_csv(data, filename):
    if not data:
        print("Kaydedilecek veri bulunamadı.")
        return

    # CSV başlıkları
    fieldnames = ["title", "price", "rating", "availability"]

    with open(filename, mode="w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)

    print(f"\nİşlem tamamlandı! Toplam {len(data)} kitap '{filename}' dosyasına kaydedildi.")

if __name__ == "__main__":
    books = scrape_all_books()
    save_to_csv(books, CSV_FILE)