import pandas as pd

# Leo el archivo CSV
df = pd.read_csv("ud4/Básicos/alumnos.csv")

# Renombro las columnas 'nota' y 'edad' usando rename() porque no hay la columna horas de estudio
df_renombrado = df.rename(columns={
    "nota": "calificacion",
    "edad": "años"
})

# Muestro el DataFrame con las columnas en un orden distinto al original
df_reordenado = df_renombrado[["curso", "nombre", "calificacion", "años"]]

print("DataFrame con columnas renombradas y reordenadas:")
print(df_reordenado)