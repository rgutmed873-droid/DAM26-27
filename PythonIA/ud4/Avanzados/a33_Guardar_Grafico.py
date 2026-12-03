import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Leo el archivo CSV
df = pd.read_csv("ud4/Básicos/alumnos.csv")

# Genero el histograma de las notas con seaborn
sns.histplot(data=df, x="nota", bins=5, color="steelblue")
plt.title("Distribución de las notas")
plt.xlabel("Nota")
plt.ylabel("Número de alumnos")
plt.xlim(0, 10)
plt.tight_layout()

# Guardo el gráfico en un archivo PNG en lugar de mostrarlo con plt.show()
plt.savefig("ud4/Avanzados/archivo.png")
plt.close()

print("Gráfico guardado correctamente en ud4/Avanzados/archivo.png")