import pandas as pd

df = pd.read_csv('products-2025-09-23.csv', sep=';', encoding='windows-1251')
print(df[["name(ru-ru)", "price"]])
new_df = df["name(ru-ru)"].copy()
new_df.to_csv('data.txt', sep=';', index=False, encoding='utf-8')