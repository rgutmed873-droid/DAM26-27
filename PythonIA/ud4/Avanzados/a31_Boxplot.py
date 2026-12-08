import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Leo el archivo CSV
df = pd.read_csv("ud4/Básicos/alumnos.csv")

# Dibujo el diagrama de cajas
sns.boxplot(data=df, x="curso", y="nota")

# Añado título, etiquetas y ajusto la escala vertical (0 a 10)
plt.title("Distribución de notas por curso")
plt.xlabel("Curso")
plt.ylabel("Nota")
plt.ylim(0, 10)

# Muestro el gráfico por pantalla
plt.show()