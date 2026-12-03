import pandas as pd

# Leo el archivo CSV
df = pd.read_csv("ud4/Básicos/alumnos.csv")

# Busco las filas con notas fuera del rango de 0 a 10
fuera_rango = df[(df["nota"] < 0) | (df["nota"] > 10)]
print("Registros con notas fuera de rango:")
print(fuera_rango)

# Elimino las filas con notas no válidas quedándome solo con el rango [0, 10]
# Explicación: Si una nota es menor que 0 o mayor que 0 sería un error porque 
# cuando se evalua a una persona no puede ser menor que 0 o mayor que 10 por lo que
# elimino las filas que no cumplan ese criterio
df_valido = df[df["nota"].between(0, 10)]

print("\nDataFrame con notas válidas:")
print(df_valido)