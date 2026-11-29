import pandas as pd

url = "https://ourworldindata.org/grapher/share-of-individuals-using-the-internet.csv?v=1&csvType=full&useColumnShortNames=false"
df = pd.read_csv(url, storage_options={"User-Agent": "Our World In Data data fetch/1.0"})

df.columns = ["pays", "code_pays", "annee", "valeur"]
df = df.dropna(subset=["code_pays", "valeur"])
df = df[~df["code_pays"].str.startswith("OWID")]

df.to_csv("internet_long.csv", index=False)
print(df.tail())
print(len(df), "lignes")
print("Annee max :", df["annee"].max())