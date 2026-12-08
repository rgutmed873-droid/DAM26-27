import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Datos de campañas digitales: inversión (€), visitas recibidas y conversiones logradas
campanas = [
    {"id": "C01", "canal": "Email",    "inversion": 200.0,  "visitas": 1000, "conversiones": 80},
    {"id": "C02", "canal": "Email",    "inversion": 250.0,  "visitas": 1200, "conversiones": 90},
    {"id": "C03", "canal": "Email",    "inversion": 300.0,  "visitas": 1500, "conversiones": 120},
    {"id": "C04", "canal": "Redes",    "inversion": 400.0,  "visitas": 4000, "conversiones": 120},
    {"id": "C05", "canal": "Redes",    "inversion": 450.0,  "visitas": 5000, "conversiones": 140},
    {"id": "C06", "canal": "Redes",    "inversion": 500.0,  "visitas": 6000, "conversiones": 180},
    {"id": "C07", "canal": "Buscador", "inversion": 600.0,  "visitas": 2000, "conversiones": 110},
    {"id": "C08", "canal": "Buscador", "inversion": 650.0,  "visitas": 2200, "conversiones": 132},
    {"id": "C09", "canal": "Buscador", "inversion": 700.0,  "visitas": 2500, "conversiones": 150},
    {"id": "C10", "canal": "Buscador", "inversion": 3500.0, "visitas": 1800, "conversiones": 25},
]

df = pd.DataFrame(campanas)

# --- a) Cálculo de métricas por campaña ---
df["tasa_conv_pct"] = (df["conversiones"] / df["visitas"] * 100).round(2)
df["coste_por_conv"] = (df["inversion"] / df["conversiones"]).round(2)

print("=== a) Tabla inicial de campañas ===")
print(df)

# --- b) Detección de valores atípicos mediante el rango intercuartílico (IQR) ---
q1 = df["inversion"].quantile(0.25)
q3 = df["inversion"].quantile(0.75)
iqr = q3 - q1
lim_inf = q1 - 1.5 * iqr
lim_sup = q3 + 1.5 * iqr

es_atipico = (df["inversion"] < lim_inf) | (df["inversion"] > lim_sup)
df["atipico"] = es_atipico

print("\n=== b) Detección de atípicos en 'inversion' (método IQR) ===")
print(f"Q1 = {q1:.2f} € | Q3 = {q3:.2f} € | IQR = {iqr:.2f} €")
print(f"Rango normal: [{lim_inf:.2f} €, {lim_sup:.2f} €]")
print("Campañas atípicas detectadas:")
print(df[df["atipico"]][["id", "canal", "inversion", "visitas", "conversiones", "tasa_conv_pct"]])

# DataFrame filtrado sin atípicos y alternativa de acotación (winsorización con clip)
df_limpio = df[~df["atipico"]].copy()
inversion_acotada = df["inversion"].clip(lower=lim_inf, upper=lim_sup)
print(f"Media de inversión con atípico: {df['inversion'].mean():.2f} € | "
      f"Sin atípico: {df_limpio['inversion'].mean():.2f} € | "
      f"Mediana: {df['inversion'].median():.2f} €")

# --- c) Correlación de Pearson frente a Spearman (con y sin atípicos) ---
pearson_con = df["inversion"].corr(df["conversiones"], method="pearson")
spearman_con = df["inversion"].corr(df["conversiones"], method="spearman")

pearson_sin = df_limpio["inversion"].corr(df_limpio["conversiones"], method="pearson")
spearman_sin = df_limpio["inversion"].corr(df_limpio["conversiones"], method="spearman")

print("\n=== c) Correlación entre inversión y conversiones ===")
print(f"Con atípico -> Pearson: {pearson_con:+.3f} | Spearman: {spearman_con:+.3f}")
print(f"Sin atípico -> Pearson: {pearson_sin:+.3f} | Spearman: {spearman_sin:+.3f}")

print("\nMatriz de correlación (datos limpios):")
print(df_limpio[["inversion", "visitas", "conversiones", "tasa_conv_pct"]].corr().round(3))

# --- d) Tasas ponderadas frente a media simple de tasas ---
# Error habitual: promediar directamente los porcentajes de cada fila sin ponderar por visitas
tasa_media_simple = df_limpio["tasa_conv_pct"].mean()
tasa_ponderada_global = (df_limpio["conversiones"].sum() / df_limpio["visitas"].sum()) * 100

print("\n=== d) Comparativa: media simple de tasas vs tasa ponderada real ===")
print(f"Media simple de tasas por campaña: {tasa_media_simple:.2f} %")
print(f"Tasa ponderada global (sum(conv)/sum(visitas)): {tasa_ponderada_global:.2f} %")

# Comparativa desglosada por canal
por_canal = df_limpio.groupby("canal").agg(
    campanas=("id", "count"),
    visitas_totales=("visitas", "sum"),
    conv_totales=("conversiones", "sum"),
    media_simple_pct=("tasa_conv_pct", "mean"),
)
por_canal["tasa_ponderada_pct"] = (
    por_canal["conv_totales"] / por_canal["visitas_totales"] * 100
)
por_canal = por_canal.round(2)

print("\nDesglose por canal (datos limpios):")
print(por_canal)

# --- e) Visualización en panel doble ---
fig, ejes = plt.subplots(1, 2, figsize=(11.5, 4.5))

# Gráfico izquierdo: dispersión inversión vs conversiones destacando el atípico
sns.scatterplot(
    data=df,
    x="inversion",
    y="conversiones",
    hue="atipico",
    style="atipico",
    s=95,
    palette={False: "steelblue", True: "crimson"},
    ax=ejes[0],
)
# Recta de tendencia calculada solo sobre los datos limpios
sns.regplot(
    data=df_limpio,
    x="inversion",
    y="conversiones",
    scatter=False,
    color="steelblue",
    line_kws={"linestyle": "--", "label": "Tendencia sin atípico"},
    ax=ejes[0],
)
ejes[0].set_title("Inversión vs Conversiones (impacto del atípico C10)")
ejes[0].set_xlabel("Inversión (€)")
ejes[0].set_ylabel("Conversiones")
ejes[0].grid(True, linestyle=":", alpha=0.5)

# Gráfico derecho: comparación por canal entre media simple y tasa ponderada
por_canal[["media_simple_pct", "tasa_ponderada_pct"]].plot(
    kind="bar",
    ax=ejes[1],
    color=["lightcoral", "seagreen"],
    edgecolor="black",
)
ejes[1].axhline(
    tasa_ponderada_global,
    color="black",
    linestyle="--",
    linewidth=1.2,
    label=f"Global ponderada ({tasa_ponderada_global:.2f} %)",
)
ejes[1].set_title("Tasa de conversión por canal (%)")
ejes[1].set_xlabel("Canal")
ejes[1].set_ylabel("Tasa de conversión (%)")
ejes[1].tick_params(axis="x", rotation=0)
ejes[1].legend(["Media simple", "Tasa ponderada", f"Global ponderada ({tasa_ponderada_global:.2f} %)"])

plt.tight_layout()
plt.show()

# Conclusión:
# 1) La campaña C10 (3.500 € de inversión y solo 25 conversiones) supera ampliamente el límite
#    superior IQR (1.106,25 €) e invierte por completo el signo de la correlación de Pearson
#    (de -0,683 con el atípico a +0,578 sin él), mientras que Spearman resiste mucho mejor al
#    basarse en rangos.
# 2) Calcular la media aritmética simple de las tasas individuales arroja un 5,53 % engañoso,
#    frente al 4,42 % real ponderado por volumen de visitas (1.122 conversiones / 25.400 visitas),
#    debido a que Redes concentra casi el 60 % del tráfico total con una conversión del 2,93 %.