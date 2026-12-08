import numpy as np
import matplotlib.pyplot as plt

# filas = días (lunes a viernes), columnas = franjas (mañana, tarde, noche); kWh
consumo = np.array([
    [14.0, 20.5, 6.0],
    [15.5, np.nan, 5.5],
    [13.0, 22.0, 7.5],
    [16.0, 19.0, np.nan],
    [12.5, 17.5, 6.5],
])

# --- a) Dimensiones, tipo y selecciones ---
print("=== a) Exploración e indexación ===")
print("Forma (shape):", consumo.shape)
print("Tipo de dato (dtype):", consumo.dtype)
print("Miércoles por la tarde (fila 2, col 1):", consumo[2, 1], "kWh")
print("Franja de mañana completa:", consumo[:, 0])
print("Jueves completo:", consumo[3, :])

# --- b) Media con NaN, conteo de huecos y nanmean ---
print("\n=== b) Tratamiento de valores que faltan ===")
print("consumo.mean():", consumo.mean())
# Explicación: devuelve nan porque en NumPy los valores NaN se propagan en las
# operaciones aritméticas estándar; basta un solo NaN para invalidar el promedio.

faltan = np.isnan(consumo).sum()
print("Lecturas que faltan:", faltan)

# Predicción de formas antes de ejecutar:
# - media_franja (axis=0): colapsa las 5 filas (días) -> forma (3,)
# - media_dia (axis=1): colapsa las 3 columnas (franjas) -> forma (5,)
media_franja = np.nanmean(consumo, axis=0)
media_dia = np.nanmean(consumo, axis=1)

print("Media de cada franja (mañana, tarde, noche):", np.round(media_franja, 3), "| forma:", media_franja.shape)
print("Media de cada día (L a V):", np.round(media_dia, 3), "| forma:", media_dia.shape)

# --- c) Relleno de huecos con np.where y broadcasting ---
print("\n=== c) Matriz completa sin huecos ===")
completo = np.where(np.isnan(consumo), media_franja, consumo)
print(np.round(completo, 3))
# Explicación: se pueden combinar (5, 3) y (3,) gracias al broadcasting de NumPy.
# Al alinear las dimensiones desde la derecha, (3,) se expande virtualmente a (1, 3)
# y se replica a lo largo de las 5 filas, aplicando a cada columna la media de su franja.

# --- d) Totales y máximos ---
print("\n=== d) Totales por día y posiciones máximas ===")
total_dia = completo.sum(axis=1)
total_franja = completo.sum(axis=0)
dia_mayor_consumo = total_dia.argmax() + 1  # +1 porque 1 = lunes
pos_franja_max = total_franja.argmax()

print("Consumo total de cada día (L a V):", np.round(total_dia, 3))
print(f"Día de mayor consumo (1=lunes): {dia_mayor_consumo} (miércoles, {total_dia.max():.2f} kWh)")
print(f"Posición de la franja con más consumo (índice 0): {pos_franja_max} (tarde, {total_franja.max():.2f} kWh)")

# --- e) Alertas, límite superior y exceso ---
print("\n=== e) Alertas y recortes ===")
alertas = completo > 18
print("Total de alertas (> 18 kWh):", alertas.sum())
print("Alertas por franja (mañana, tarde, noche):", alertas.sum(axis=0))

limitado = np.minimum(completo, 18)
kwh_recortados = (completo - limitado).sum()
print(f"kWh recortados al limitar a 18 kWh: {kwh_recortados:.2f} kWh")

exceso_15 = np.maximum(completo - 15, 0)
print("Exceso sobre 15 kWh (sin negativos):\n", np.round(exceso_15, 3))

# --- f) Depuración ---
print("\n=== f) Depuración ===")
# Errores en el código original:
# 1) Falta la comilla de cierre tras "Nº de alertas: " y en Python no se puede
#    concatenar directamente un str con un entero usando '+' (daría TypeError).
# 2) completo.mean(alertas) pasa la matriz booleana como primer argumento (axis),
#    donde se espera un número de eje. Hay que filtrar primero con completo[alertas].
print("Nº de alertas:", alertas.sum())
print(f"Consumo medio en alerta: {completo[alertas].mean():.3f} kWh")

# --- g) Visualización en panel doble ---
dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]
fig, ejes = plt.subplots(1, 2, figsize=(11, 4.5))

# Izquierda: total de cada día como líneas con marcadores
ejes[0].plot(dias, total_dia, marker="o", linewidth=2, color="steelblue")
ejes[0].set_title("Consumo total diario del laboratorio")
ejes[0].set_xlabel("Día de la semana")
ejes[0].set_ylabel("Consumo total (kWh)")
ejes[0].grid(True, linestyle="--", alpha=0.5)

# Derecha: histograma de todas las lecturas de completo (ravel y 5 intervalos)
ejes[1].hist(completo.ravel(), bins=5, color="darkorange", edgecolor="black")
ejes[1].set_title("Distribución de lecturas por franja")
ejes[1].set_xlabel("Consumo (kWh)")
ejes[1].set_ylabel("Frecuencia (nº de lecturas)")

plt.tight_layout()
plt.show()

# Conclusión:
# El 100 % de las alertas (4 de 4) se concentran exclusivamente en la franja de tarde
# (lunes: 20,5 kWh; martes imputado: 19,75 kWh; miércoles: 22,0 kWh; jueves: 19,0 kWh),
# quedando únicamente el viernes por debajo del límite con 17,5 kWh. Ni la mañana
# (máx. 16,0 kWh) ni la noche (máx. 7,5 kWh) superan nunca los 18 kWh.