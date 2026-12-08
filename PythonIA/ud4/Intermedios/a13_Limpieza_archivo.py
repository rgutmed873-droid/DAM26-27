import pandas as pd

# Leo el CSV que tiene problemas
df = pd.read_csv("ud4/Intermedios/inventario.csv")
print("DataFrame original:")
print(df)

# Detecto cuantos valores nulos hay en el documento
print("\nValores nulos por columna:")
print(df.isna().sum())

# Aquí elimino las filas duplicadas
df_limpio = df.drop_duplicates()

# Elimino las filas que no tengan valor
df_limpio = df_limpio.dropna()

print("\nDataFrame limpio:")
print(df_limpio)