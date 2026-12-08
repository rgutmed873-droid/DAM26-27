import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

registro = [
    {"id_socio": 1, "nombre": " laura", "sede": "centro", "edad": "34", "cuota": "29,90"},
    {"id_socio": 1, "nombre": "LAURA", "sede": "Centro", "edad": "34", "cuota": "29,90"},
    {"id_socio": 2, "nombre": "pedro", "sede": "NORTE", "edad": "51", "cuota": "24,50"},
    {"id_socio": 3, "nombre": "Marta ", "sede": "norte", "edad": "n/d", "cuota": "24,50"},
    {"id_socio": 4, "nombre": "jose luis", "sede": "Centro", "edad": "230", "cuota": "35"},
    {"id_socio": 5, "nombre": "Ana", "sede": "sur", "edad": "28", "cuota": None},
    {"id_socio": 6, "nombre": "eva", "sede": "Sur", "edad": "45", "cuota": "19,90"},
    {"id_socio": 7, "nombre": "Raúl", "sede": "centro", "edad": "39", "cuota": "32,00"},
    {"id_socio": 8, "nombre": "sara", "sede": "norte", "edad": "23", "cuota": "n/d"},
    {"id_socio": 9, "nombre": "Iván", "sede": "SUR", "edad": "61", "cuota": "18,50"},
    {"id_socio": 6, "nombre": "Eva", "sede": "sur", "edad": "45", "cuota": "21,90"},
]

# Parte B: cuotas de 4 sedes; la sede "Este" no envió su dato
s = pd.Series([29.9, 24.5, None, 19.9], index=["Centro", "Norte", "Este", "Sur"])

# --- a) Creación del DataFrame, tipos y nulos iniciales ---
df = pd.DataFrame(registro)
print("=== a) Tipos de datos iniciales ===")
print(df.dtypes)
print("\nNulos por columna:\n", df.isnull().sum())
# Explicación: edad y cuota no son numéricas porque los valores vienen almacenados
# como cadenas de texto, contienen textos no numéricos ("n/d") y cuota usa coma
# decimal (",") en lugar de punto (".").

# --- b) Detección y limpieza de filas duplicadas tras normalizar texto ---
print("\n=== b) Duplicadas antes y después de normalizar ===")
print("Duplicadas antes de normalizar:", df.duplicated().sum())

df["nombre"] = df["nombre"].str.strip().str.title()
df["sede"] = df["sede"].str.strip().str.title()

print("Duplicadas después de normalizar:", df.duplicated().sum())
df = df.drop_duplicates().copy()

# --- c) Control de socios repetidos (subset="id_socio") ---
print("\n=== c) Socios con id_socio repetido ===")
print("Registros con id_socio repetido:", df["id_socio"].duplicated().sum())
print("Filas con keep='first':", len(df.drop_duplicates(subset="id_socio", keep="first")))
print("Filas con keep='last':", len(df.drop_duplicates(subset="id_socio", keep="last")))
print("Filas con keep=False:", len(df.drop_duplicates(subset="id_socio", keep=False)))

# Nos quedamos con keep="last" porque el enunciado indica que la última fila
# de un mismo socio contiene su cuota vigente (Eva pasa de 19,90 € a 21,90 €).
df = df.drop_duplicates(subset="id_socio", keep="last").copy()

# --- d) Conversión de edad y cuota a numéricas ---
df["edad"] = pd.to_numeric(df["edad"], errors="coerce")
df["cuota"] = pd.to_numeric(df["cuota"].str.replace(",", ".", regex=False), errors="coerce")

print("\n=== d) Tipos tras convertir a numérico ===")
print(df.dtypes)

# --- e) Filtrado de edades fuera de rango (16 a 99 años) ---
df["edad"] = np.where(df["edad"].between(16, 99), df["edad"], np.nan)

# --- f) Imputación de nulos con medianas y comprobación ---
df["cuota"] = df["cuota"].fillna(df.groupby("sede")["cuota"].transform("median"))
df["edad"] = df["edad"].fillna(df["edad"].median())

print("\n=== f) Tabla limpia y comprobación de cero nulos ===")
print(df)
print("¿Quedan cero nulos en toda la tabla?:", df.isnull().sum().sum() == 0)

# --- g) Operaciones sobre la Series s ---
print("\n=== g) Series de cuotas por sede ===")
media_s = s.mean()
s_rellena = s.fillna(media_s)
sedes_mayor_20 = s_rellena[s_rellena > 20].index.tolist()

print(f"Media de s: {media_s:.2f}")
print("Sedes con cuota > 20 tras rellenar:", sedes_mayor_20)
# Nota sobre "Este": al rellenar el hueco con la media (24,77 € > 20 €), "Este" SÍ entra
# en la lista ['Centro', 'Norte', 'Este'] (la que queda fuera es "Sur" con 19,90 €).
# "Este" solo habría quedado fuera si se hubiera filtrado s > 20 antes de rellenar,
# porque en pandas cualquier comparación con NaN (NaN > 20) devuelve False.

# --- h) Visualización: histograma y diagrama de cajas ---
fig, ejes = plt.subplots(1, 2, figsize=(11, 4.5))

sns.histplot(data=df, x="edad", bins=5, color="steelblue", edgecolor="black", ax=ejes[0])
ejes[0].set_title("Distribución de edad de los socios")
ejes[0].set_xlabel("Edad (años)")
ejes[0].set_ylabel("Número de socios")

sns.boxplot(data=df, x="sede", y="cuota", hue="sede", palette="Set2", legend=False, ax=ejes[1])
ejes[1].set_title("Distribución de cuota por sede")
ejes[1].set_xlabel("Sede")
ejes[1].set_ylabel("Cuota (€)")

plt.tight_layout()
plt.show()

# Respuestas del apartado h):
# - Sede con la mediana más alta: Centro (32,00 €, frente a 24,50 € en Norte y 20,20 € en Sur).
# - El histograma muestra la forma detallada de la distribución dentro de cada tramo
#   (frecuencias por intervalo, posibles huecos o varios picos/multimodalidad), algo que
#   el diagrama de cajas resume en cinco estadísticos.
# - El diagrama de cajas es preferible para comparar varios grupos en paralelo de un vistazo
#   (medianas, dispersión intercuartílica y atípicos) sin que las barras se solapen.