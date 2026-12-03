import pandas as pd

# 1. Cargamos el archivo CSV de la actividad 4
df = pd.read_csv("Básicos/alumnos.csv")

# 2. Calculamos las estadísticas descriptivas del DataFrame
print("Estadísticas descriptivas:")
print(df.describe())

