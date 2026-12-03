import pandas as pd

# Leo el archivo CSV
df = pd.read_csv("ud4/Intermedios/Notas_Cursos.csv")

# Agrupo los datos por el curso y nota
por_curso = df.groupby("curso")["nota"]

# Calculo la media, la máxima y mínima de cada curso
media_curso = por_curso.mean().round(2)
maxima_curso = por_curso.max()
num_alumnos = por_curso.count()

# Muestro los resultados por pantalla
print("Nota media por curso:")
print(media_curso)

print("\nNota máxima por curso:")
print(maxima_curso)

print("\nNúmero de alumnos por curso:")
print(num_alumnos)