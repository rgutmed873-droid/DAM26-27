import numpy as np

#Creo el array 

notas = np.array([7.5, 4.0, 9.0, 3.5, 6.0, 8.5, 4.8, 5.0])

#Aqui voy a separar los aprobados de los suspensos
aprobados = notas[notas >= 5]
suspensos = notas[notas < 5]

print("Notas originales: ", notas)
print("Aprobados: ", aprobados)
print("Suspensos: ", suspensos)

#Sustituyo en el array las notas que son suspensas
notas [notas < 5] = 0
print("Notas corregidas: ", notas)

#En este punto calculo la desviación típica del array
print("Desviación típica: ", notas.std())