import pandas as pd
import matplotlib.pyplot as plt

# Leo el archivo CSV
df = pd.read_csv("ud4/Avanzados/ventas_mensuales.csv")

# Creo la figura
plt.figure(figsize=(10, 4.5))

# Dibujo el gráfico de líneas con marcadores en cada mes
plt.plot(df["mes"], df["ventas"], marker="o", color="steelblue", linewidth=2)

# Añado una línea horizontal de referencia con la media anual
media = df["ventas"].mean()
plt.axhline(media, color="gray", linestyle="--", linewidth=1, label=f"Media anual ({media:.0f} €)")

# Añado título, etiquetas, rotación en el eje X y leyenda
plt.title("Evolución mensual de las ventas (12 meses)")
plt.xlabel("Mes")
plt.ylabel("Ventas (€)")
plt.xticks(rotation=45)
plt.legend()
plt.grid(True, linestyle=":", alpha=0.6)
plt.tight_layout()

#Muestro el gráfico por pantalla
plt.show()