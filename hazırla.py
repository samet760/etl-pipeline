import pandas as pd
import sqlite3

df = pd.read_csv("satislar2.csv")
kat = pd.read_csv("kategoriler.csv")

baglanti = sqlite3.connect("kaynak.db")
df.to_sql("satislar", baglanti, if_exists="replace", index=False)
kat.to_sql("kategoriler", baglanti, if_exists="replace", index=False)
baglanti.close()


