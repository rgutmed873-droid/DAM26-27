import numpy as np

#Creo el array de numpy con las notas del alumno
notas = np.array([7.5, 4.0, 9.0, 5.0, 6.5])

#Calculo la media, el máximo y el mínimo de las notas
print("Notas: ", notas)
print("Media: ", notas.mean())
print("Nota máxima: ", notas.max())
print("Nota mínima: ", notas.min())

#Aquí cuento cuantas notas son y las aprobadas
aprobados = notas >= 5
print("Número de aprobados: ", aprobados.sum())