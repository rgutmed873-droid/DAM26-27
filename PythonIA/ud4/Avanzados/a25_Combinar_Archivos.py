import pandas as pd

# Leo los archivos CSV
df_alumnos = pd.read_csv("ud4/Avanzados/alumnos.csv")
df_notas = pd.read_csv("ud4/Avanzados/notas.csv")

# Combino ambos DataFrames usando 'id_alumno' como columna común
df_combinado = pd.merge(df_alumnos, df_notas, on="id_alumno")

print("DataFrame combinado:")
print(df_combinado)

# Calculo la nota media por curso sobre el resultado combinado
media_por_curso = df_combinado.groupby("curso")["nota"].mean().round(2)

print("\nNota media por curso:")
print(media_por_curso)