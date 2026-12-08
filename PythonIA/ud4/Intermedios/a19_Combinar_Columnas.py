import pandas as pd

# Leo el archivo CSV
df = pd.read_csv("ud4/Intermedios/alumnos_nombres.csv")

# Combino ambas columnas separadas por un espacio en una nueva columna
df["nombre_completo"] = df["nombre"] + " " + df["apellidos"]

# Muestro por pantalla
print(df)