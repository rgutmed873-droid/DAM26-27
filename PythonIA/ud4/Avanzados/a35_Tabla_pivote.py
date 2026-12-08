import pandas as pd

# Leo el archivo CSV notas_asignaturas
df = pd.read_csv("Avanzados/notas_asignaturas.csv")

# Defino una tabla en la que calculo la media de las notas y su total
tabla_pivote = df.pivot_table(
    values="nota",
    index="curso",
    columns="asignatura",
    aggfunc=["mean", "sum"]
).round(2)

# Muestro el resultado por pantalla
print("Media y suma de notas por curso y asignatura:")
print(tabla_pivote)