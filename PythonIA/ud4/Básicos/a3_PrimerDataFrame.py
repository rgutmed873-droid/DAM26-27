import pandas as pd

#Creo el DataFrame como un diccionario de listas
alumnos = pd.DataFrame({
    "nombre": ["Ana", "Luis", "Eva", "Pepe"],
    "curso" : ["2ºDAM", "2ºDAM", "1ºDAM", "1ºASIR"],
    "nota" : [7.5, 5.0, 9.0, 6.5]
})

#Muestro el DataFrame por la pantalla del terminal
print(alumnos)
print("\nDimensiones (filas, columnas): ", alumnos.shape)