import pandas as pd

# Leo el archivo CSV
df = pd.read_csv("ud4/Básicos/alumnos.csv")

# Ordeno los alumnos por nota de mayor a menor
alumnos_ordenados = df.sort_values(by="nota", ascending=False)

# Muestro el resultado por pantalla
print("Alumnos ordenados de mayor a menor nota:")
print(alumnos_ordenados)

# Exporto el resultado a un nuevo CSV sin incluir la columna de índice
alumnos_ordenados.to_csv("ud4/Básicos/alumnos_ordenados.csv", index=False)