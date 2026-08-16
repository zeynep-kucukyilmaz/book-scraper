# 🕷️ Multi-Page Book Scraper

Python, Requests ve BeautifulSoup4 kullanılarak geliştirilmiş çok sayfalı (multi-page) veri kazıma ve veri işleme botu.

## 🚀 Özellikler
- **Çok Sayfalı Kazıma:** Sayfalandırma (Pagination) yapısını otomatik gezerek veri toplar.
- **Veri Temizleme (Data Cleaning):** Karakter ve para birimi sembollerini ayıklayarak temiz veri üretir.
- **Dışa Aktarma (Export):** Toplanan verileri UTF-8 formatında yapılandırılmış `CSV` dosyasına kaydeder.
- **Etik Kazıma (Rate Limiting):** İstekler arası gecikme (`time.sleep`) ile hedef sunucu yükünü dengeler.

## 🛠️ Teknolojiler
- Python 3
- Requests
- BeautifulSoup4 (bs4)
- CSV Module

## 📂 Proje Yapısı
```text
py_scraper/
├── scraper.py          # Veri kazıma ve CSV kayıt motoru
├── books_scraped.csv   # Çıktı veri dosyası
├── requirements.txt    # Proje bağımlılıkları
└── README.md           # Dokümantasyon