import pandas as pd

# Leemos el archivo CSV
df = pd.read_csv("Básicos/alumnos.csv")

#Con el describe mostramos los valores númericos que sería la edad y nota
print("Resumen estadístico:")
print(df.describe())

#Escojo solo los nombres y nota de los alumnos
print("\nSolo nombres y notas:")
print(df[["nombre", "nota"]])

#Aquí creo el filtro de aprobados para luego mostrarlos
aprobados = df[df["nota"] >= 5]
print("\nAlumnos aprobados:")
print(aprobados)

#Aquí hago otro filtro en el que se meustre solos los aprobados de 2ºDAM
aprobados_2dam = df[(df["curso"] == "2ºDAM") & (df["nota"] >= 5)]
print("\nAprobados de 2ºDAM:")
print(aprobados_2dam)

#Por último creo una columna que sea la de aprobado
df["aprobado"] = df["nota"] >= 5
print("\nDataFrame con columna 'aprobado':")
print(df)