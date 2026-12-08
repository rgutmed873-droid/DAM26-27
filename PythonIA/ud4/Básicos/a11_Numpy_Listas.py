import time
import numpy as np

# Creo la lista de python y otra array de Numpy de 100.000 números
lista = list(range(100000))
array_np = np.array(lista)

# Medio el tiempo para calcular la media de la lista de Python
inicio_lista = time.time()
media_lista = sum(lista) / len(lista)
fin_lista = time.time()
tiempo_lista = fin_lista - inicio_lista

# Aquí mido el tiempo para calcular la media de la array de Numpy
inicio_np = time.time()
media_np = array_np.mean()
fin_np = time.time()
tiempo_np = fin_np - inicio_np

# Muestro los resultados por pantalla
print("Media lista:", media_lista, "- Tiempo:", tiempo_lista, "segundos")
print("Media NumPy:", media_np, "- Tiempo:", tiempo_np, "segundos")

