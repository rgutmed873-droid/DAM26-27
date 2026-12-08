import pandas as pd
import matplotlib.pyplot as plt

# Leo el archivo CSV
df = pd.read_csv("ud4/Básicos/alumnos.csv")

# Creo una figura con 1 fila y 2 columnas de gráficos (lado a lado)
fig, ejes = plt.subplots(1, 2, figsize=(10, 4))

# Gráfico izquierdo (ejes[0]): Histograma de las notas
ejes[0].hist(df["nota"], bins=5, color="skyblue", edgecolor="black")
ejes[0].set_title("Distribución de las notas")
ejes[0].set_xlabel("Nota")
ejes[0].set_ylabel("Número de alumnos")
ejes[0].set_xlim(0, 10)

# Gráfico derecho (ejes[1]): Barras de la nota media por curso
media_curso = df.groupby("curso")["nota"].mean()
ejes[1].bar(media_curso.index, media_curso.values, color="salmon", edgecolor="black")
ejes[1].set_title("Nota media por curso")
ejes[1].set_xlabel("Curso")
ejes[1].set_ylabel("Nota media")
ejes[1].set_ylim(0, 10)

# Ajusto los márgenes para que no se solapen los textos y muestro la figura
plt.tight_layout()
plt.show()