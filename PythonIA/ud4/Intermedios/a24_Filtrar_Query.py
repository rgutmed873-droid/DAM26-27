import pandas as pd

# Leo el archivo CSV
df = pd.read_csv("ud4/Básicos/alumnos.csv")

# Filtro los alumnos aprobados usando el método .query()
aprobados_query = df.query("nota >= 5")

# Filtro los alumnos aprobados con el filtrado booleano clásico
aprobados_booleano = df[df["nota"] >= 5]

# Muestro ambos resultados y compruebo que coinciden exactamente
print("Aprobados con .query():")
print(aprobados_query)

print("\nAprobados con filtrado booleano clásico:")
print(aprobados_booleano)

print("\n¿Son idénticos ambos DataFrames?:", aprobados_query.equals(aprobados_booleano))