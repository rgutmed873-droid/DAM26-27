import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Leo el archivo CSV
df = pd.read_csv("ud4/Básicos/alumnos.csv")

# Creo una figura con dos paneles lado a lado
fig, ejes = plt.subplots(1, 2, figsize=(11, 4))

# Gráfico izquierdo: Histograma de las notas con seaborn
sns.histplot(data=df, x="nota", bins=5, color="steelblue", ax=ejes[0])
ejes[0].set_title("Distribución de las notas")
ejes[0].set_xlabel("Nota")
ejes[0].set_ylabel("Número de alumnos")
ejes[0].set_xlim(0, 10)

# Gráfico derecho: Diagrama de dispersión entre horas_estudio y nota
sns.scatterplot(data=df, x="horas_estudio", y="nota", color="darkorange", s=70, ax=ejes[1])
ejes[1].set_title("Relación entre horas de estudio y nota")
ejes[1].set_xlabel("Horas de estudio semanales")
ejes[1].set_ylabel("Nota")
ejes[1].set_ylim(0, 10)

plt.tight_layout()
plt.show()

