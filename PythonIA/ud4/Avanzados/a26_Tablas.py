import pandas as pd

# Leo el archivo CSV
df = pd.read_csv("ud4/Avanzados/notas_asignaturas.csv")

# Creo la tabla pivote con la nota media de cada asignatura en cada curso
tabla_pivote = df.pivot_table(
    values="nota",
    index="curso",
    columns="asignatura",
    aggfunc="mean"
).round(2)

# Muestro el resultado por pantalla
print("Nota media de cada asignatura por curso:")
print(tabla_pivote)