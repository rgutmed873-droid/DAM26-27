import pandas as pd
import matplotlib
matplotlib.use("TkAgg")
import matplotlib.pyplot as plt

# Leo el archivo CSV
df = pd.read_csv("ud4/Intermedios/Notas_Cursos.csv")

# Calculo la nota media de cada curso
media_curso = df.groupby("curso")["nota"].mean()

# Genero el gráfico de barras con matplotlib
plt.bar(media_curso.index, media_curso.values, color="steelblue", edgecolor="black")

# Añado título, etiquetas en los ejes y ajusto el rango de notas (0 a 10)
plt.title("Nota media por curso")
plt.xlabel("Curso")
plt.ylabel("Nota media")
plt.ylim(0, 10)

# Muestro el gráfico por pantalla
plt.show()