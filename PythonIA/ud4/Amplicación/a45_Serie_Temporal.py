import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

# Registros de reservas diarias por canal durante dos semanas completas (lunes a domingo)
# Incluye fechas desordenadas, espacios/mayúsculas irregulares y ausencia de reservas telefónicas en domingo
datos_reservas = [
    {"fecha": "2026-10-06", "canal": " web ",     "reservas": 10, "ingresos": 400.0},
    {"fecha": "2026-10-05", "canal": "Web",       "reservas": 12, "ingresos": 480.0},
    {"fecha": "2026-10-05", "canal": "APP",       "reservas": 8,  "ingresos": 320.0},
    {"fecha": "2026-10-05", "canal": "Teléfono",  "reservas": 5,  "ingresos": 225.0},
    {"fecha": "2026-10-06", "canal": "app",       "reservas": 9,  "ingresos": 360.0},
    {"fecha": "2026-10-06", "canal": "teléfono ", "reservas": 4,  "ingresos": 180.0},
    {"fecha": "2026-10-07", "canal": "Web",       "reservas": 14, "ingresos": 560.0},
    {"fecha": "2026-10-07", "canal": "App",       "reservas": 11, "ingresos": 440.0},
    {"fecha": "2026-10-07", "canal": "Teléfono",  "reservas": 6,  "ingresos": 270.0},
    {"fecha": "2026-10-08", "canal": "Web",       "reservas": 15, "ingresos": 600.0},
    {"fecha": "2026-10-08", "canal": "App",       "reservas": 12, "ingresos": 480.0},
    {"fecha": "2026-10-08", "canal": "Teléfono",  "reservas": 5,  "ingresos": 225.0},
    {"fecha": "2026-10-09", "canal": "Web",       "reservas": 22, "ingresos": 990.0},
    {"fecha": "2026-10-09", "canal": "App",       "reservas": 18, "ingresos": 810.0},
    {"fecha": "2026-10-09", "canal": "Teléfono",  "reservas": 8,  "ingresos": 400.0},
    {"fecha": "2026-10-10", "canal": "Web",       "reservas": 28, "ingresos": 1260.0},
    {"fecha": "2026-10-10", "canal": "App",       "reservas": 24, "ingresos": 1080.0},
    {"fecha": "2026-10-10", "canal": "Teléfono",  "reservas": 10, "ingresos": 500.0},
    {"fecha": "2026-10-11", "canal": "Web",       "reservas": 20, "ingresos": 900.0},
    {"fecha": "2026-10-11", "canal": "App",       "reservas": 16, "ingresos": 720.0},
    {"fecha": "2026-10-12", "canal": "Web",       "reservas": 14, "ingresos": 560.0},
    {"fecha": "2026-10-12", "canal": "App",       "reservas": 12, "ingresos": 480.0},
    {"fecha": "2026-10-12", "canal": "Teléfono",  "reservas": 4,  "ingresos": 180.0},
    {"fecha": "2026-10-13", "canal": "Web",       "reservas": 13, "ingresos": 520.0},
    {"fecha": "2026-10-13", "canal": "App",       "reservas": 14, "ingresos": 560.0},
    {"fecha": "2026-10-13", "canal": "Teléfono",  "reservas": 5,  "ingresos": 225.0},
    {"fecha": "2026-10-14", "canal": "Web",       "reservas": 16, "ingresos": 640.0},
    {"fecha": "2026-10-14", "canal": "App",       "reservas": 15, "ingresos": 600.0},
    {"fecha": "2026-10-14", "canal": "Teléfono",  "reservas": 4,  "ingresos": 180.0},
    {"fecha": "2026-10-15", "canal": "Web",       "reservas": 18, "ingresos": 720.0},
    {"fecha": "2026-10-15", "canal": "App",       "reservas": 17, "ingresos": 680.0},
    {"fecha": "2026-10-15", "canal": "Teléfono",  "reservas": 6,  "ingresos": 270.0},
    {"fecha": "2026-10-16", "canal": "Web",       "reservas": 25, "ingresos": 1125.0},
    {"fecha": "2026-10-16", "canal": "App",       "reservas": 23, "ingresos": 1035.0},
    {"fecha": "2026-10-16", "canal": "Teléfono",  "reservas": 7,  "ingresos": 350.0},
    {"fecha": "2026-10-17", "canal": "Web",       "reservas": 32, "ingresos": 1440.0},
    {"fecha": "2026-10-17", "canal": "App",       "reservas": 29, "ingresos": 1305.0},
    {"fecha": "2026-10-17", "canal": "Teléfono",  "reservas": 9,  "ingresos": 450.0},
    {"fecha": "2026-10-18", "canal": "Web",       "reservas": 22, "ingresos": 990.0},
    {"fecha": "2026-10-18", "canal": "App",       "reservas": 20, "ingresos": 900.0},
]

# --- a) Limpieza de texto, conversión a datetime y ordenación ---
df = pd.DataFrame(datos_reservas)
df["fecha"] = pd.to_datetime(df["fecha"])
df["canal"] = df["canal"].str.strip().str.title()
df = df.sort_values(["fecha", "canal"]).reset_index(drop=True)

print("=== a) Primeras filas tras normalizar fecha y canal ===")
print(df.head(6))
print("Rango temporal:", df["fecha"].min().strftime("%Y-%m-%d"), "a", df["fecha"].max().strftime("%Y-%m-%d"))

# --- b) Serie diaria completa por canal (pivot_table + asfreq) ---
# Al pivotar y reindexar con frecuencia diaria ("D"), los domingos sin reservas
# telefónicas quedan explícitos como 0 en lugar de desaparecer de la serie.
serie_diaria = (
    df.pivot_table(values="reservas", index="fecha", columns="canal", aggfunc="sum", fill_value=0)
    .asfreq("D", fill_value=0)
)
serie_diaria["Total"] = serie_diaria.sum(axis=1)
serie_diaria["Acumulado"] = serie_diaria["Total"].cumsum()
serie_diaria["Media_Movil_3d"] = serie_diaria["Total"].rolling(window=3, min_periods=1).mean().round(2)

print("\n=== b) Serie temporal diaria por canal, acumulado y media móvil (3 días) ===")
print(serie_diaria)

# --- c) Estacionalidad semanal: laborables frente a fin de semana ---
analisis_dias = serie_diaria[["App", "Teléfono", "Web", "Total"]].copy()
analisis_dias["tipo_dia"] = analisis_dias.index.dayofweek.map(
    lambda d: "Fin de semana" if d >= 5 else "Laborable"
)

resumen_tipo_dia = analisis_dias.groupby("tipo_dia")[["Web", "App", "Teléfono", "Total"]].mean().round(2)
print("\n=== c) Media diaria de reservas: laborable vs fin de semana ===")
print(resumen_tipo_dia)

# --- d) Remuestreo semanal (resample) y variación entre semanas ---
semanal = serie_diaria[["Web", "App", "Teléfono", "Total"]].resample("W").sum()
semanal.index = ["Semana 1 (05-11 oct)", "Semana 2 (12-18 oct)"]
variacion_pct = (semanal.pct_change().iloc[-1] * 100).round(2)

print("\n=== d) Totales semanales por canal y crecimiento Semana 2 vs Semana 1 (%) ===")
print(semanal)
print("\nVariación porcentual Semana 2 respecto a Semana 1 (%):")
print(variacion_pct)

# Resumen global de reservas e ingresos por canal
resumen_canal = df.groupby("canal").agg(
    reservas_totales=("reservas", "sum"),
    ingresos_totales=("ingresos", "sum"),
)
resumen_canal["cuota_reservas_pct"] = (
    resumen_canal["reservas_totales"] / resumen_canal["reservas_totales"].sum() * 100
).round(2)
resumen_canal["ticket_medio"] = (
    resumen_canal["ingresos_totales"] / resumen_canal["reservas_totales"]
).round(2)
print("\n=== Resumen global por canal (14 días) ===")
print(resumen_canal.sort_values("reservas_totales", ascending=False))

# --- e) Visualización temporal en panel doble ---
fig, ejes = plt.subplots(1, 2, figsize=(12, 4.8))

# Gráfico izquierdo: evolución diaria por canal + media móvil del total
colores = {"Web": "steelblue", "App": "seagreen", "Teléfono": "darkorange"}
for canal in ["Web", "App", "Teléfono"]:
    ejes[0].plot(
        serie_diaria.index,
        serie_diaria[canal],
        marker="o",
        linewidth=1.8,
        label=canal,
        color=colores[canal],
    )

ejes[0].plot(
    serie_diaria.index,
    serie_diaria["Media_Movil_3d"],
    linestyle="--",
    linewidth=2,
    color="black",
    label="Media móvil 3d (Total)",
)
ejes[0].set_title("Evolución diaria de reservas por canal")
ejes[0].set_xlabel("Fecha")
ejes[0].set_ylabel("Número de reservas")
ejes[0].xaxis.set_major_formatter(mdates.DateFormatter("%d/%m"))
ejes[0].tick_params(axis="x", rotation=30)
ejes[0].grid(True, linestyle=":", alpha=0.5)
ejes[0].legend()

# Gráfico derecho: comparativa semanal de reservas por canal
semanal[["Web", "App", "Teléfono"]].plot(
    kind="bar",
    ax=ejes[1],
    color=["steelblue", "seagreen", "darkorange"],
    edgecolor="black",
)
ejes[1].set_title("Reservas semanales por canal (Semana 1 vs Semana 2)")
ejes[1].set_xlabel("Periodo")
ejes[1].set_ylabel("Reservas semanales")
ejes[1].tick_params(axis="x", rotation=0)

plt.tight_layout()
plt.show()

# Conclusión:
# En las dos semanas analizadas se registraron 562 reservas por un importe de 24.410,00 €.
# La Web lidera el volumen con 261 reservas (46,44 %, 11.185 €), seguida de la App con 228
# (40,57 %, 9.770 €) y el Teléfono con 73 (12,99 %, 3.455 €). El negocio crece un +18,68 %
# en la segunda semana (de 257 a 305 reservas) impulsado sobre todo por la App (+32,65 %),
# mientras el canal telefónico retrocede un -7,89 % y carece de actividad los domingos.
# Además, existe una marcada estacionalidad de fin de semana: la media diaria sube un +49,15 %
# los sábados y domingos (52,50 reservas/día frente a 35,20 en días laborables).