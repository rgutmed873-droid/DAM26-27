import numpy as np

# Creo un array 2D (las filas son 4 alumnos) y (las columnas son las asignaturas)
notas = np.array([
    [7.0, 8.0, 6.0],   # Alumno 0
    [5.0, 6.0, 7.0],   # Alumno 1
    [9.0, 8.0, 10.0],  # Alumno 2
    [5.0, 6.0, 4.0]    # Alumno 3
])

# Calculo la media por alumno
media_alumnos = notas.mean(axis=1)

# Calculo la media por asignatura
media_asignaturas = notas.mean(axis=0)

print("Tabla de notas (4 alumnos x 3 asignaturas):")
print(notas)
print("\nMedia por alumno (axis=1):", media_alumnos)
print("Media por asignatura (axis=0):", media_asignaturas)