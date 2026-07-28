# ETL Pipeline: CSV to SQLite

CSV dosyalarından veri çeken, temizleyen, dönüştüren ve bir SQLite veritabanına yükleyip sorgulayan basit bir uçtan uca ETL pipeline'ı. Python ve pandas ile yazıldı.

## Ne yapıyor?

Bu proje temel bir ETL (Extract - Transform - Load) akışını uçtan uca kuruyor:

- **Extract:** CSV dosyalarından ham veriyi okur.
- **Transform:** Veriyi temizler ve dönüştürür (eksik değerleri atma, birleştirme, gruplama, yeniden adlandırma).
- **Load:** İşlenmiş veriyi bir SQLite veritabanına yazar.
- **Query:** Veritabanına SQL sorguları atarak sonuçları kontrol eder.

## Kullanılan teknolojiler

- Python
- pandas
- SQLite

## Nasıl çalıştırılır?

git clone https://github.com/samet760/etl-pipeline.git
cd etl-pipeline
python -m venv venv
venv\Scripts\activate
pip install pandas
python pipeline.py


## Proje yapısı

- `pipeline.py` — ana ETL akışını çalıştıran dosya
- `etl.py` — çekme/dönüştürme/yükleme adımları
- `*.csv` — kaynak veriler
- `*.db` — üretilen SQLite veritabanları

## Sırada ne var?

- SQL window functions ile daha ileri sorgular
- Veri modelleme ve dbt entegrasyonu
- API'den veri çekme (ingestion) adımı
