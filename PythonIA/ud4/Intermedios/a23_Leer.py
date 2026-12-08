import pandas as pd

# Creo el archivo CSV con separador ';' y codificación 'latin-1'
with open("ud4/Básicos/alumnos_latin1.csv", "w", encoding="latin-1") as f:
    f.write("nombre;curso;ciudad\n")
    f.write("Ana García;2ºDAM;Córdoba\n")
    f.write("Íñigo Núñez;1ºDAM;Málaga\n")
    f.write("Lucía Peña;2ºASIR;Sevilla\n")

# Leo el archivo ajustando los parámetros sep y encoding de read_csv()
df = pd.read_csv("ud4/Básicos/alumnos_latin1.csv", sep=";", encoding="latin-1")

# Muestro el DataFrame resultante por pantalla
print(df)