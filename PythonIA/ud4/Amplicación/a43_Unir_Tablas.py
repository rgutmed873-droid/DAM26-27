import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Tabla 1: Ventas registradas (claves con espacios, minúsculas, sin guion y un código huérfano)
ventas = pd.DataFrame([
    {"id_venta": "V1", "cod_cliente": " c-01 ", "comercial": "Elena", "importe_bruto": 450.0},
    {"id_venta": "V2", "cod_cliente": "C02",    "comercial": "Javier", "importe_bruto": 180.0},
    {"id_venta": "V3", "cod_cliente": "c-03",   "comercial": "Elena", "importe_bruto": 1250.0},
    {"id_venta": "V4", "cod_cliente": "C-01",   "comercial": "Javier", "importe_bruto": 820.0},
    {"id_venta": "V5", "cod_cliente": "C-04",   "comercial": "Lucía", "importe_bruto": 600.0},
    {"id_venta": "V6", "cod_cliente": "c03",    "comercial": "Lucía", "importe_bruto": 1500.0},
    {"id_venta": "V7", "cod_cliente": "C-02",   "comercial": "Elena", "importe_bruto": 220.0},
    {"id_venta": "V8", "cod_cliente": "C-99",   "comercial": "Javier", "importe_bruto": 300.0},
])

# Tabla 2: Maestro de clientes (incluye un duplicado tras normalizar y un cliente sin compras)
clientes = pd.DataFrame([
    {"cliente_id": "C-01", "nombre": "Ana García", "tipo": "Empresa"},
    {"cliente_id": "c-01", "nombre": "Ana García", "tipo": "Empresa"},
    {"cliente_id": "C-02", "nombre": "Luis Pérez", "tipo": "Particular"},
    {"cliente_id": "C-03", "nombre": "Marta Ruiz", "tipo": "Empresa"},
    {"cliente_id": "C-04", "nombre": "Carlos Gil", "tipo": "Autónomo"},
    {"cliente_id": "C-05", "nombre": "Sofía Vega", "tipo": "Particular"},
])

# --- a) Normalización de claves problemáticas y deduplicación del maestro ---
def normalizar_codigo(serie):
    limpia = serie.str.strip().str.upper()
    # Inserta guion si viene como "C02" -> "C-02"
    return limpia.str.replace(r"^C(\d+)$", r"C-\1", regex=True)

ventas["clave_cliente"] = normalizar_codigo(ventas["cod_cliente"])
clientes["clave_cliente"] = normalizar_codigo(clientes["cliente_id"])

print("=== a) Duplicados en maestro de clientes tras normalizar ===")
print("Filas duplicadas por clave_cliente:", clientes["clave_cliente"].duplicated().sum())
clientes_unicos = clientes.drop_duplicates(subset="clave_cliente", keep="first").copy()

# --- b) Auditoría del cruce (outer + indicator) y unión definitiva (left) ---
auditoria = pd.merge(
    ventas[["id_venta", "clave_cliente", "importe_bruto"]],
    clientes_unicos[["clave_cliente", "nombre"]],
    on="clave_cliente",
    how="outer",
    indicator=True,
)
print("\n=== b) Diagnóstico de registros huérfanos (_merge) ===")
print(auditoria[auditoria["_merge"] != "both"])

# Unión definitiva conservando todas las ventas y validando relación muchos-a-uno
df = pd.merge(
    ventas,
    clientes_unicos[["clave_cliente", "nombre", "tipo"]],
    on="clave_cliente",
    how="left",
    validate="many_to_one",
)
df["nombre"] = df["nombre"].fillna("Cliente No Registrado")
df["tipo"] = df["tipo"].fillna("Sin Catalogar")

# --- c) Clasificación de ventas en tramos con pd.cut ---
# Tramos: [0, 300) -> Básico | [300, 1000) -> Estándar | [1000, inf) -> Premium
df["tramo"] = pd.cut(
    df["importe_bruto"],
    bins=[0, 300, 1000, np.inf],
    labels=["Básico", "Estándar", "Premium"],
    right=False,
)
print("\n=== c) Ventas unidas y clasificadas por tramo ===")
print(df[["id_venta", "clave_cliente", "nombre", "comercial", "importe_bruto", "tramo"]])

# --- d) Reparto de ingresos por venta y reparto proporcional de un fondo extra ---
# Comisión variable según tramo (10 %, 15 %, 20 %) y tasa fija de plataforma (5 %)
tasas_comercial = {"Básico": 0.10, "Estándar": 0.15, "Premium": 0.20}
TASA_PLATAFORMA = 0.05

pct_com = df["tramo"].map(tasas_comercial).astype(float)
df["ingreso_comercial"] = (df["importe_bruto"] * pct_com).round(2)
df["ingreso_plataforma"] = (df["importe_bruto"] * TASA_PLATAFORMA).round(2)
df["ingreso_empresa"] = (
    df["importe_bruto"] - df["ingreso_comercial"] - df["ingreso_plataforma"]
).round(2)

# Comprobación de cuadre exacto fila a fila
cuadre_ok = np.isclose(
    df["ingreso_empresa"] + df["ingreso_comercial"] + df["ingreso_plataforma"],
    df["importe_bruto"],
).all()
print(f"\n=== d) Comprobación de cuadre en el reparto: {cuadre_ok} ===")

resumen_tramo = df.groupby("tramo", observed=False)[
    ["importe_bruto", "ingreso_empresa", "ingreso_comercial", "ingreso_plataforma"]
].sum()
print("\nReparto acumulado por tramo (€):")
print(resumen_tramo)

# Reparto proporcional de un fondo extra de 600 € según la facturación de cada comercial
FONDO_EXTRA = 600.0
resumen_comercial = df.groupby("comercial", as_index=True).agg(
    num_ventas=("id_venta", "count"),
    facturacion=("importe_bruto", "sum"),
    comision_directa=("ingreso_comercial", "sum"),
)
resumen_comercial["peso_pct"] = (
    resumen_comercial["facturacion"] / resumen_comercial["facturacion"].sum() * 100
).round(2)
resumen_comercial["reparto_fondo"] = (
    resumen_comercial["facturacion"] / resumen_comercial["facturacion"].sum() * FONDO_EXTRA
).round(2)
resumen_comercial["total_comercial"] = (
    resumen_comercial["comision_directa"] + resumen_comercial["reparto_fondo"]
).round(2)

print("\n=== e) Resumen y reparto proporcional por comercial ===")
print(resumen_comercial)

# --- f) Visualización del reparto ---
fig, ejes = plt.subplots(1, 2, figsize=(11.5, 4.5))

# Gráfico izquierdo: reparto apilado de ingresos por tramo
resumen_tramo[["ingreso_empresa", "ingreso_comercial", "ingreso_plataforma"]].plot(
    kind="bar",
    stacked=True,
    ax=ejes[0],
    color=["steelblue", "darkorange", "mediumseagreen"],
    edgecolor="black",
)
ejes[0].set_title("Reparto de ingresos por tramo de venta")
ejes[0].set_xlabel("Tramo")
ejes[0].set_ylabel("Euros (€)")
ejes[0].tick_params(axis="x", rotation=0)
ejes[0].legend(["Empresa", "Comercial", "Plataforma"])

# Gráfico derecho: comisión directa frente a reparto proporcional del fondo por comercial
resumen_comercial[["comision_directa", "reparto_fondo"]].plot(
    kind="bar",
    stacked=True,
    ax=ejes[1],
    color=["darkorange", "gold"],
    edgecolor="black",
)
ejes[1].set_title("Retribución por comercial (comisión + fondo 600 €)")
ejes[1].set_xlabel("Comercial")
ejes[1].set_ylabel("Euros (€)")
ejes[1].tick_params(axis="x", rotation=0)
ejes[1].legend(["Comisión directa", "Fondo proporcional"])

plt.tight_layout()
plt.show()

# Conclusión:
# Tras normalizar las claves de cliente y depurar el duplicado de C-01 en el maestro,
# el cruce detecta la venta V8 asociada a un código inexistente (C-99, 300 €) y un cliente
# registrado sin compras (C-05). Sobre una facturación total de 5.320,00 €, la empresa
# retiene 4.138,50 € (77,79 %), los comerciales perciben 915,50 € en comisiones directas
# y la plataforma 266,00 €. En el reparto proporcional del fondo de 600 €, Lucía lidera
# la retribución total con 626,84 € (390,00 € de comisión + 236,84 € del fondo).