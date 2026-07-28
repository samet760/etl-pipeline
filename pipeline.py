import pandas as pd
import sqlite3

kaynak = sqlite3.connect("kaynak.db")
df = pd.read_sql("SELECT * FROM satislar", kaynak)
df1 = pd.read_sql("SELECT * FROM kategoriler", kaynak)
kaynak.close()


df=pd.read_csv("satislar2.csv")
ham=pd.read_csv("satislar2.csv")
df1=pd.read_csv("kategoriler.csv")
startlen=len(ham)


print(f"star with {startlen} rows ")
df["urun"]=df["urun"].str.lower().str.strip()
df["fiyat"]=pd.to_numeric(df["fiyat"],errors="coerce")
onceki=len(df)
df=df.dropna(subset=["fiyat"])
print(f"{onceki-len(df)} rows dropped: price missing")

onceki=len(df)
df=df[df["fiyat"]>0]
print(f"{onceki-len(df)} rows dropped: negative price")

onceki=len(df)
df=df.drop_duplicates()
print(f"{onceki-len(df)} rows dropped: duplicates")

ham1 = df["tarih"]
t1 = pd.to_datetime(ham1, errors="coerce", format="ISO8601")
t2 = pd.to_datetime(ham1, errors="coerce", dayfirst=True, format="mixed")
df["tarih"] = t1.fillna(t2)
print(f"{len(df)} rows")
join=pd.merge(df,df1 ,on="urun")


baglanti = sqlite3.connect("market.db")
join.to_sql("satislar_temiz", baglanti, if_exists="replace", index=False)
baglanti.close()
