import pandas as pd

# Leo el archivo CSV
df = pd.read_csv("ud4/Básicos/alumnos.csv")

# Cuento cuantos alumnos hay en cada curso
alumnos_por_curso = df["curso"].value_counts()

# Mostramos el resultado por pantalla
print("Número de alumnos por curso:")
print(alumnos_por_curso)