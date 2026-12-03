import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Leo el archivo CSV
df = pd.read_csv("ud4/Básicos/alumnos.csv")

# Calculo la matriz de correlación solo de las columnas numéricas
corr = df.corr(numeric_only=True)
print("Matriz de correlación:")
print(corr.round(2))

# Dibujo el mapa de calor con seaborn
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", vmin=-1, vmax=1)
plt.title("Matriz de correlación entre variables numéricas")

# Muestro el gráfico por pantalla
plt.show()

