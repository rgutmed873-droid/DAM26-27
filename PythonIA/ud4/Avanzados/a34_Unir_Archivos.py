import pandas as pd

# Leo los tres archivos CSV
df_enero = pd.read_csv("Avanzados/ventas_enero.csv")
df_febrero = pd.read_csv("Avanzados/ventas_febrero.csv")
df_marzo = pd.read_csv("Avanzados/ventas_marzo.csv")

# Apilo las filas de los tres DataFrames en uno solo con pd.concat()
df_trimestre = pd.concat([df_enero, df_febrero, df_marzo], ignore_index=True)

print("Ventas unificadas del primer trimestre:")
print(df_trimestre)

# Calculo el total de ventas del trimestre
# Muestro por la pantalla la suma total del trimestre y uso el .sum para sumar el total del trimestre
total_trimestre = df_trimestre["importe"].sum()
print(f"\nTotal de ventas del trimestre: {total_trimestre} €")