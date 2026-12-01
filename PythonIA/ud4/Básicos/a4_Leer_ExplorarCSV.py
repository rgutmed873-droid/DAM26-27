import pandas as pd

#Leo el archivo CSV
df = pd.read_csv("Básicos/alumnos.csv")

#Muestro las 5 primeras filas del archivo
print("Primeras filas (head):")
print(df.head())

#Con shape miro las dimensiones del archivo
print("\nDimensiones (filas, columnas):", df.shape)

#Muestro la información que contiene el DataFrame
print("\nInformación del DataFrame:")
df.info()