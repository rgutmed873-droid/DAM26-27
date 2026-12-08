import pandas as pd
import matplotlib.pyplot as plt

# Reservas del restaurante pedagógico del centro (ciclo de Hostelería)
reservas = [
    {"id": 1, "sala": "salón", "turno": "comida", "mes": "oct", "comensales": 4, "importe": 92.0},
    {"id": 2, "sala": "terraza", "turno": "comida", "mes": "oct", "comensales": 2, "importe": 38.0},
    {"id": 3, "sala": "salón", "turno": "cena", "mes": "oct", "comensales": 6, "importe": 165.0},
    {"id": 4, "sala": "privado", "turno": "cena", "mes": "oct", "comensales": 10, "importe": 310.0},
    {"id": 5, "sala": "terraza", "turno": "comida", "mes": "nov", "comensales": 3, "importe": 54.0},
    {"id": 6, "sala": "salón", "turno": "comida", "mes": "nov", "comensales": 2, "importe": 47.0},
    {"id": 6, "sala": "salón", "turno": "comida", "mes": "nov", "comensales": 2, "importe": 47.0},
    {"id": 7, "sala": "privado", "turno": "comida", "mes": "nov", "comensales": 8, "importe": 196.0},
    {"id": 8, "sala": "salón", "turno": "cena", "mes": "nov", "comensales": 5, "importe": 140.0},
    {"id": 9, "sala": "terraza", "turno": "comida", "mes": "nov", "comensales": 4, "importe": 70.0},
    {"id": 10, "sala": "salón", "turno": "cena", "mes": "nov", "comensales": 3, "importe": 99.0},
]

# --- a) Limpieza de duplicados y columna por_comensal ---
df = pd.DataFrame(reservas).drop_duplicates().copy()
df["por_comensal"] = (df["importe"] / df["comensales"]).round(2)
print("=== a) DataFrame limpio con gasto por comensal ===")
print(df)

# --- b) Agregación con nombre por sala y estadísticas por turno ---
resumen_sala = df.groupby("sala").agg(
    num_reservas=("id", "count"),
    importe_total=("importe", "sum"),
    media_por_comensal=("por_comensal", "mean"),
).round(2)

resumen_turno = df.groupby("turno")["importe"].agg(["mean", "max"]).round(2)

print("\n=== b) Resumen por sala ===")
print(resumen_sala)
print("\n=== b) Media y máximo de importe por turno ===")
print(resumen_turno)

# --- c) Agrupación por sala y turno (MultiIndex y unstack) ---
importe_multi = df.groupby(["sala", "turno"])["importe"].sum()
importe_tabla = importe_multi.unstack(fill_value=0)
num_reservas_tabla = df.groupby(["sala", "turno"])["id"].count().unstack(fill_value=0)

print("\n=== c) Importe por sala y turno (MultiIndex) ===")
print(importe_multi)
print("\n=== c) Importe por sala y turno (unstack con 0) ===")
print(importe_tabla)
print("\n=== c) Número de reservas por sala y turno ===")
print(num_reservas_tabla)

# --- d) Traza: groupby frente a pivot_table ---
# Predicción antes de ejecutar:
# - df.groupby("mes")["importe"].sum() devolverá una Series 1D indexada por 'mes'
#   ('nov': 606.0, 'oct': 605.0) con nombre 'importe' y sin cabecera de columna.
# - df.pivot_table(values="importe", index="mes", aggfunc="sum") devolverá un
#   DataFrame 2D con los mismos valores, pero presentado como tabla con cabecera
#   de columna 'importe'.
print("\n=== d) Comparación groupby vs pivot_table ===")
print("Con groupby (Series):\n", df.groupby("mes")["importe"].sum())
print("\nCon pivot_table (DataFrame):\n", df.pivot_table(values="importe", index="mes", aggfunc="sum"))

# --- e) Peso (%) y máximo dentro de su sala con transform ---
total_su_sala = df.groupby("sala")["importe"].transform("sum")
max_su_sala = df.groupby("sala")["importe"].transform("max")

df["peso_sala_pct"] = ((df["importe"] / total_su_sala) * 100).round(2)
df["mayor_de_su_sala"] = df["importe"] == max_su_sala
print("\n=== e) Peso (%) y mayor reserva de cada sala ===")
print(df[["id", "sala", "importe", "peso_sala_pct", "mayor_de_su_sala"]])

# --- f) Ordenación, first() y diferencia entre loc e iloc ---
# Sin ascending=False, sort_values ordenaría de menor a mayor y .first() devolvería
# la reserva con MENOS comensales de cada turno en lugar de la que tiene más.
mas_comensales_turno = (
    df.sort_values("comensales", ascending=False)
    .groupby("turno")
    .first()
)
print("\n=== f) Reserva con más comensales de cada turno ===")
print(mas_comensales_turno)

ordenado = df.sort_values("importe", ascending=False)
print("\nComparación loc vs iloc sobre 'ordenado':")
print("ordenado.loc[1, 'id']:", ordenado.loc[1, "id"])
print("ordenado.iloc[0]['id']:", ordenado.iloc[0]["id"])
# Explicación: ordenado conserva las etiquetas de índice originales de df.
# - ordenado.iloc[0]['id'] accede por posición física (la primera fila tras ordenar),
#   devolviendo el id 4 (reserva de 310 €).
# - ordenado.loc[1, 'id'] busca la fila cuya etiqueta de índice original es 1
#   (correspondiente al id 2, de 38 €), independientemente de dónde haya quedado al ordenar.

# --- g) Porcentajes, max/idxmax y tabla pivote sala x mes ---
totales_sala = df.groupby("sala")["importe"].sum().sort_values(ascending=False)
pct_sala = ((totales_sala / totales_sala.sum()) * 100).round(2)

print("\n=== g) Porcentaje del importe total por sala ===")
print(pct_sala)
print(f"Importe máximo por sala: {totales_sala.max()} € | Sala líder: {totales_sala.idxmax()}")

pivote = df.pivot_table(
    values="importe",
    index="sala",
    columns="mes",
    aggfunc="sum",
    fill_value=0,
)
print("\nTabla pivote sala x mes (€):\n", pivote)

sala_top, mes_top = pivote.stack().idxmax()
print(f"Combinación sala-mes con mayor importe: {sala_top} en {mes_top} ({pivote.loc[sala_top, mes_top]} €)")
print(f"Sala con mayor total acumulado: {pivote.sum(axis=1).idxmax()} ({pivote.sum(axis=1).max()} €)")
print(f"Mes con mayor total acumulado: {pivote.sum(axis=0).idxmax()} ({pivote.sum(axis=0).max()} €)")

# --- h) Marcado con .loc y Copy-on-Write en pandas 3.0 ---
df["revisar"] = False
df.loc[df["por_comensal"] < 20, "revisar"] = True
print("\n=== h) Reservas marcadas para revisar (< 20 €/comensal) ===")
print(df[df["revisar"]][["id", "sala", "comensales", "importe", "por_comensal", "revisar"]])

# Explicación: en pandas 3.0 está activo por defecto Copy-on-Write (CoW). Al escribir
# df[df["por_comensal"] < 20]["revisar"] = True se realiza una indexación encadenada:
# el primer corchete devuelve una copia temporal del subconjunto y la asignación modifica
# esa copia desechable sin alterar el DataFrame original (lanzando además ChainedAssignmentError).
# Con .loc se realiza la selección y escritura en un único paso directo sobre df.

# --- i) Visualización de la tabla pivote y conclusión ---
fig, ejes = plt.subplots(1, 2, figsize=(11, 4.5))

pivote.plot(kind="bar", ax=ejes[0], edgecolor="black")
ejes[0].set_title("Importe por sala y mes (barras agrupadas)")
ejes[0].set_xlabel("Sala")
ejes[0].set_ylabel("Importe (€)")
ejes[0].tick_params(axis="x", rotation=0)

pivote.plot(kind="bar", stacked=True, ax=ejes[1], edgecolor="black")
ejes[1].set_title("Importe por sala y mes (barras apiladas)")
ejes[1].set_xlabel("Sala")
ejes[1].set_ylabel("Importe (€)")
ejes[1].tick_params(axis="x", rotation=0)

plt.tight_layout()
plt.show()

# Conclusión:
# El restaurante facturó 1.211 € en 10 reservas válidas, repartidos de forma muy equilibrada
# entre octubre (605 €) y noviembre (606 €). El salón lidera los ingresos totales con 543 €
# (44,84 %, distribuidos en 5 reservas), seguido muy de cerca por el privado con 506 €
# (41,78 % con solo 2 reservas de gran formato, alcanzando el pico mensual en octubre con 310 €).
# Por el contrario, la terraza apenas aporta el 13,38 % (162 €) y concentra las 3 reservas
# por debajo de 20 €/comensal (17,50 € a 19,00 €), por lo que conviene revisar los menús o
# suplementos ofertados en esa zona.