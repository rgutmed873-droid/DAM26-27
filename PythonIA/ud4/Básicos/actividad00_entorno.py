#Importanción de las Librerías
import sys
import numpy as np
import pandas as pd
import matplotlib
import matplotlib.pyplot as plt
import seaborn as sns
import sklearn

# a) Mostrar versiones de Python y librerías
print("Python:", sys.version)
print("numpy:", np.__version__)
print("pandas:", pd.__version__)
print("matplotlib:", matplotlib.__version__)
print("seaborn:", sns.__version__)
print("scikit-learn:", sklearn.__version__)

# b) Array de numpy con 5 notas y su media
notas = np.array([7.5, 8.0, 6.5, 9.0, 7.0])
print("\nMedia de notas:", notas.mean())

# c) DataFrame con asignatura y nota, y su describe()
df = pd.DataFrame({
    "asignatura": ["Programación", "Bases de Datos", "Sistemas", "Marcas", "Entornos"],
    "nota": notas
})
print("\nResumen estadístico:")
print(df.describe())

# d) Gráfico de barras, guardar como PNG y mostrar
plt.bar(df["asignatura"], df["nota"])
plt.title("Notas del curso - Rafa")
plt.xlabel("Asignatura")
plt.ylabel("Nota")
plt.savefig("entorno_ok.png")
plt.show()