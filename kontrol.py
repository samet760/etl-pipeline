import pandas as pd
import sqlite3

baglanti = sqlite3.connect("market.db")

revenue_list = pd.read_sql("SELECT kategori, SUM(fiyat) AS revenue FROM satislar_temiz GROUP BY kategori HAVING revenue>100 ORDER BY revenue DESC", baglanti)
product_revenue =pd.read_sql("SELECT urun,COUNT(urun) AS adet,SUM(fiyat) AS revenue  FROM satislar_temiz GROUP BY urun  ORDER BY revenue DESC",baglanti)
daily_revenue =pd.read_sql("SELECT tarih ,SUM(fiyat) AS revenue FROM satislar_temiz GROUP BY tarih ",baglanti)
most_revenue=pd.read_sql("SELECT kategori, SUM(fiyat) AS revenue FROM satislar_temiz GROUP BY kategori ORDER BY revenue DESC LIMIT 1 ",baglanti  )

print(revenue_list)
print(product_revenue)
print(daily_revenue)
print(most_revenue)

baglanti.close()
