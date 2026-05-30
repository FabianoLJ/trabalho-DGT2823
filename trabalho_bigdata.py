import pandas as pd
import numpy as np

print("MICROATIVIDADE 1")
df = pd.read_csv("dados.csv", sep=";", engine="python")
print(df)

print("\nMICROATIVIDADE 2")
subconjunto = df[["ID", "Date", "Calories"]]
print(subconjunto)

print("\nMICROATIVIDADE 3")
pd.set_option("display.max_rows", 9999)
print(df.to_string())

print("\nMICROATIVIDADE 4")
print("Primeiras 10 linhas:")
print(df.head(10))

print("\nÚltimas 10 linhas:")
print(df.tail(10))

print("\nMICROATIVIDADE 5")
print(df.info())
print("\nTotal de linhas:", df.shape[0])
print("Total de colunas:", df.shape[1])
print("\nValores nulos:")
print(df.isnull().sum())
print("\nTipos de dados:")
print(df.dtypes)
print("\nMemória utilizada:")
print(df.memory_usage(deep=True))

print("\nTRABALHO PRÁTICO")

df_limpo = df.copy()

df_limpo["Calories"] = df_limpo["Calories"].fillna(0)
print("\nCalories nulos substituídos por 0:")
print(df_limpo)

df_limpo["Date"] = df_limpo["Date"].fillna("1900/01/01")
print("\nDate nulo substituído por 1900/01/01:")
print(df_limpo)

df_limpo["Date"] = df_limpo["Date"].replace("1900/01/01", np.nan)

df_limpo["Date"] = df_limpo["Date"].replace("20201226", "2020/12/26")

df_limpo["Date"] = df_limpo["Date"].astype(str).str.replace("'", "", regex=False)

df_limpo["Date"] = pd.to_datetime(df_limpo["Date"], format="%Y/%m/%d", errors="coerce")

print("\nDate convertida para datetime:")
print(df_limpo)

df_limpo = df_limpo.dropna(subset=["Date"])

print("\nDATAFRAME FINAL LIMPO:")
print(df_limpo)

print("\nINFORMAÇÕES FINAIS:")
print(df_limpo.info())