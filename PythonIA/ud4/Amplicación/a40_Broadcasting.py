import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# Parte 2: unidades vendidas por 4 tiendas (filas) de 3 productos (columnas)
unidades = np.array([
    [10, 4, 30],
    [6, 8, 12],
    [15, 2, 40],
    [8, 6, 20],
])
precio = np.array([25.0, 120.0, 4.5])  # precio de cada producto

# Parte 3: pedidos previstos por día (filas, lunes a viernes) y turno (mañana, tarde)
pedidos = np.array([
    [52, 70],
    [48, 66],
    [60, 81],
    [45, 58],
    [66, 90],
])

# Repartidores por turno (mañana, tarde) en cada plan; el plan se repite todos los días
planes = np.array([
    [6, 8],   # plan 0
    [8, 10],  # plan 1
    [9, 12],  # plan 2
])
CAPACIDAD = 8      # pedidos que entrega un repartidor en un turno
COSTE = 60         # euros por repartidor y turno
PENALIZACION = 9   # euros por pedido que se queda sin entregar

# --- 1) Compatibilidad de formas en broadcasting ---
# Predicción previa (alineando dimensiones desde la derecha):
# - (5, 3) y (3,)    -> Compatible. (3,) pasa a (1, 3) -> resultado (5, 3).
# - (5, 3) y (5, 1) -> Compatible. El 1 se estira a 3 -> resultado (5, 3).
# - (2, 1, 3) y (4, 3) -> Compatible. (4, 3) pasa a (1, 4, 3) -> resultado (2, 4, 3).
# - (4,) y (4, 1)   -> Compatible. (4,) pasa a (1, 4) -> resultado (4, 4).
# - (5, 3) y (5,)   -> Incompatible. (5,) pasa a (1, 5); en el último eje 3 != 5 -> ValueError.

parejas = [
    ((5, 3), (3,)),
    ((5, 3), (5, 1)),
    ((2, 1, 3), (4, 3)),
    ((4,), (4, 1)),
    ((5, 3), (5,)),
]

print("=== 1) Comprobación de broadcasting ===")
for f1, f2 in parejas:
    try:
        resultado = np.ones(f1) + np.ones(f2)
        print(f"{f1} + {f2} -> Compatible | Forma resultante: {resultado.shape}")
    except ValueError:
        print(f"{f1} + {f2} -> INCOMPATIBLE (ValueError)")

# --- 2) Importes y porcentajes por tienda ---
print("\n=== 2) Ventas por tienda y producto ===")
importe = unidades * precio
total_tienda = importe.sum(axis=1)
porcentaje_tienda = (importe / total_tienda[:, np.newaxis]) * 100
diferencia_media_prod = unidades - unidades.mean(axis=0)

print("Importe por tienda y producto (€):\n", importe)
print("Total de cada tienda (€):", total_tienda)
print("Porcentaje de cada producto dentro de su tienda (%):\n", np.round(porcentaje_tienda, 2))
print("Unidades menos la media de su columna:\n", np.round(diferencia_media_prod, 2))

# --- 3) Simulación simultánea de los 3 planes (plan x día x turno) ---
print("\n=== 3) Evaluación semanal de los planes de reparto ===")
capacidad_planes = planes * CAPACIDAD  # forma (3, 2)

# pedidos[np.newaxis, :, :] tiene forma (1, 5, 2)
# capacidad_planes[:, np.newaxis, :] tiene forma (3, 1, 2)
# El resultado combina ambos ejes obteniendo forma (3, 5, 2)
pendientes = np.maximum(
    pedidos[np.newaxis, :, :] - capacidad_planes[:, np.newaxis, :],
    0
)
print("Forma de la matriz de pendientes:", pendientes.shape)

pendientes_plan = pendientes.sum(axis=(1, 2))
total_pedidos = pedidos.sum()
nivel_servicio = ((total_pedidos - pendientes_plan) / total_pedidos) * 100
coste_semanal = planes.sum(axis=1) * 5 * COSTE + pendientes_plan * PENALIZACION

for i in range(len(planes)):
    print(
        f"Plan {i} {planes[i]}: pendientes={pendientes_plan[i]} | "
        f"servicio={nivel_servicio[i]:.2f}% | coste={coste_semanal[i]} €"
    )

# --- 4) Selección óptima con restricción de servicio ---
print("\n=== 4) Selección del mejor plan ===")
plan_mas_barato = coste_semanal.argmin()
cumplen_97 = nivel_servicio >= 97.0
planes_validos = np.flatnonzero(cumplen_97)

costes_filtrados = np.where(cumplen_97, coste_semanal, np.inf)
plan_elegido = costes_filtrados.argmin()

print(f"Plan más barato en absoluto: Plan {plan_mas_barato} ({coste_semanal[plan_mas_barato]} €)")
print("Planes que entregan al menos el 97%:", planes_validos)
print(
    f"Plan más barato con >= 97% de servicio: Plan {plan_elegido} "
    f"({coste_semanal[plan_elegido]} €, servicio {nivel_servicio[plan_elegido]:.2f}%)"
)

# --- 5) Mapa de calor del plan elegido y recomendación ---
dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]
turnos = ["Mañana", "Tarde"]

sns.heatmap(
    pendientes[plan_elegido],
    annot=True,
    fmt="d",
    cmap="YlOrRd",
    xticklabels=turnos,
    yticklabels=dias
)
plt.title(f"Pedidos pendientes por día y turno - Plan {plan_elegido} (8 mañana / 10 tarde)")
plt.xlabel("Turno")
plt.ylabel("Día de la semana")
plt.tight_layout()
plt.show()

# Recomendación para la empresa:
# Se recomienda implantar el Plan 1 (8 repartidores de mañana y 10 de tarde), con un coste
# semanal de 5.517 € y un nivel de servicio del 97,96 % (623 de 636 pedidos entregados).
# Aunque el Plan 0 es 552 € más barato (4.965 €), deja 85 pedidos sin entregar (86,64 % de servicio),
# mientras que el Plan 2 encarece la semana en 783 € extra (6.300 €) solo para evitar los 13 retrasos
# puntuales del Plan 1 (concentrados el viernes: 2 por la mañana y 10 por la tarde, más 1 el miércoles tarde).