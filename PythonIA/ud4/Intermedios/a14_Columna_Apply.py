import pandas as pd

# Leo el archivo de alumnos de la carpeta de básicos
df = pd.read_csv("ud4/Básicos/alumnos.csv")

# Defino la funcion de clasificar la nota
def clasificar_nota(nota):
    if nota >= 7:
        return "Notable"
    elif nota >= 5:
        return "Aprobado"
    else:
        return "Suspenso"

# Creo la columna de categoria para la clasificación de nota
df["categoria"] = df["nota"].apply(clasificar_nota)

# Muestro por pantalla
print(df)