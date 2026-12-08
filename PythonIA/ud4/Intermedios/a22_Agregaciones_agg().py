import pandas as pd

# Leo el archivo CSV de las notas
df = pd.read_csv("ud4/Intermedios/Notas_Cursos.csv")

# Agrupo por curso y calculo media, máximo y número de alumnos a la vez
resumen_cursos = df.groupby("curso")["nota"].agg(["mean", "max", "count"])

# Muestro el resultado por pantalla
print("Resumen de notas por curso:")
print(resumen_cursos)