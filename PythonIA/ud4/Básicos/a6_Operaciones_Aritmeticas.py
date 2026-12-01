import numpy as np

# Creo el array de numpy con sus notas
notas = np.array([7.5, 4.0, 9.8, 5.0, 6.5, 8.2])

# Sumo a todas las notas 0.5 más
notas_subidas = notas + 0.5

# Aquí hago que cualquier nota que sea superior a 10 no pueda ser más de 10
notas_subidas[notas_subidas > 10] = 10

# Muestro el resultado de todas las notas, originales, modificas 
# y las medias de las notas originales y modificadas
print("Notas originales:", notas)
print("Notas (+0.5 puntos):", notas_subidas)
print("Media original:", notas.mean().round(2))
print("Nueva media:", notas_subidas.mean().round(2))