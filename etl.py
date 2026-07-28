import pandas as pd
import sqlite3

# --- EXTRACT ---
df = pd.read_csv("satislar2.csv")
ham =pd.read_csv("satislar2.csv")
startlng=len(ham)
kategori = pd.read_csv("kategoriler.csv")
# --- TRANSFORM ---
print(f"{startlng} satır ile başladı")
df["urun"]=df["urun"].str.lower().str.strip()
df["fiyat"]=pd.to_numeric(df["fiyat"],errors="coerce")
df = df.dropna(subset=["fiyat"])
change=startlng-len(df)
print(f"{change} satır değişti : fiyat yok")
onceki=len(df)
df= df[df["fiyat"]>0]
change2=onceki-len(df)
print(f"{change2} satır değişti : fiyat -")
onceki=len(df)
df=df.drop_duplicates()
change3=onceki-len(df)
print(f"{change3} satır değişti : duplicate")
ham = df["tarih"]
t1 = pd.to_datetime(ham, errors="coerce", format="ISO8601")
t2 = pd.to_datetime(ham, errors="coerce", dayfirst=True, format="mixed")
df["tarih"] = t1.fillna(t2)
print(f"{len(df)} satır kaldı")
join=pd.merge(df,kategori, on="urun")






""""
 kategori_ciro=join.groupby("kategori")["fiyat"].sum()
urun_ciro=join.groupby("urun")["fiyat"].sum().rename("ciro")
urun_adet = join.groupby("urun")["urun"].count().rename("adet")
kategori_adet = join.groupby("kategori")["urun"].count()
mstprice = join[join["fiyat"]== join["fiyat"].max()][["urun","fiyat"]]
revenue=join["fiyat"].sum()
daily_revenue=join.groupby("tarih")["fiyat"].sum()
join["ay"]= join["tarih"].dt.month
monthly_revenue=join.groupby("ay")["fiyat"].sum() """


# --- LOAD ---
baglanti = sqlite3.connect("market.db")
kategori_ciro.to_sql("kategori_ciro",baglanti, if_exists = "replace" )
urun_adet.to_sql("urun_adet",baglanti, if_exists="replace")
kategori_adet.to_sql("kategori_adet",baglanti, if_exists="replace")
join.to_sql("satislar_temiz", baglanti, if_exists="replace", index=False)
baglanti.close()

sonuc = pd.concat([urun_ciro, urun_adet], axis=1)

print(f"Daily revenues : {daily_revenue} Monthly Revenues : {monthly_revenue} ")
