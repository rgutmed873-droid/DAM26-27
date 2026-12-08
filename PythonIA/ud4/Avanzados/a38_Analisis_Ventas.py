import pandas as pd
import matplotlib.pyplot as plt

# Leo el archivo CSV
df = pd.read_csv("Avanzados/ventas.csv")

# Exploración inicial
print("=== 5 Primeras filas (head) ===")
print(df.head())
print("\n=== Información de columnas y tipos (info) ===")
df.info()
print("\n=== Estadísticas descriptivas (describe) ===")
print(df.describe())

# Limpieza de duplicados y valores nulos
print(f"\nFilas duplicadas detectadas: {df.duplicated().sum()}")
print("Valores nulos por columna:\n", df.isnull().sum())

# Elimino el registro duplicado y las filas con nulos porque sin unidades o precio
# no es posible calcular el importe real de la venta sin inventar datos.
df = df.drop_duplicates()
df = df.dropna()

# Creo la columna importe con una multiplicación del
# número de unidades por el precio
df["importe"] = df["unidades"] * df["precio"]

# Filtrado booleano: me quedo solo con la región Norte
ventas_norte = df[df["region"] == "Norte"]

# Análisis con pivot_table: importe total por categoría en la región Norte
tabla_norte = ventas_norte.pivot_table(
    values="importe",
    index="categoria",
    aggfunc="sum"
)
print("\n=== Importe total por categoría en la región Norte ===")
print(tabla_norte)

# Tabla auxiliar por región para contextualizar el peso de Norte frente al resto
por_region = df.groupby("region")["importe"].sum().sort_values(ascending=False)

# Visualización con subplots (2 gráficos lado a lado)
fig, ejes = plt.subplots(1, 2, figsize=(11, 4.5))

# Gráfico izquierdo: Importe por categoría en la región Norte (desde pivot_table)
tabla_norte.plot(kind="bar", ax=ejes[0], color="steelblue", edgecolor="black", legend=False)
ejes[0].set_title("Importe por categoría (Región Norte)")
ejes[0].set_xlabel("Categoría")
ejes[0].set_ylabel("Importe (€)")
ejes[0].tick_params(axis="x", rotation=0)

# Gráfico derecho: Comparativa del importe total por región
ejes[1].bar(por_region.index, por_region.values, color="darkorange", edgecolor="black")
ejes[1].set_title("Importe total por región")
ejes[1].set_xlabel("Región")
ejes[1].set_ylabel("Importe (€)")

plt.tight_layout()
plt.show()

# 8. Conclusión apoyada en cifras:
# Tras eliminar 1 fila duplicada y 2 registros incompletos (14 ventas válidas),
# la región Norte lidera la facturación global con 9.390 € (el 42,0 % del total).
# Dentro de Norte, Informática concentra el 68,2 % de los ingresos (6.400 €),
# muy por encima de Monitores (1.680 €) y Accesorios (1.310 €).
# Se recomienda reforzar el stock de equipos informáticos en Norte y revisar
# la captura de datos en tienda para evitar registros sin unidades o sin precio.