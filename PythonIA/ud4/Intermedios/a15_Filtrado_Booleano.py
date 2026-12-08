import pandas as pd

# Leo el archivo CSV
df = pd.read_csv("ud4/Básicos/alumnos.csv")

# utilizo el isin para filtrar los datos de un curso en concreto
cursos_concretos = df[df["curso"].isin(["2ºDAM", "1ºDAM"])]
print("Alumnos de 2ºDAM o 1ºDAM:")
print(cursos_concretos)

# con between muestro las notas entre 5 y 7
entre_5_y_7 = df[df["nota"].between(5, 7)]
print("\nAlumnos con nota entre 5 y 7:")
print(entre_5_y_7)

# con la negación muestro los alumnos suspensos
no_aprueban = df[~(df["nota"] >= 5)]
print("\nAlumnos que no aprueban:")
print(no_aprueban)