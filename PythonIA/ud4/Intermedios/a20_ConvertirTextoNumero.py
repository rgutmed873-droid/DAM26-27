import pandas as pd

# Creo el DataFrame en el tiene errores
df = pd.DataFrame({
    "nombre": ["Ana", "Luis", "Eva", "Pepe", "Marta"],
    "nota": ["7.5", "n/a", "9.0", "sin presentar", "8.2"]
})

#Muestro el DataFrame y el tipo de dato de nota
print("DataFrame original (tipo de dato de nota:", df["nota"].dtype, "):")
print(df)

# Convierto la columna 'nota' a numérico forzando los errores a NaN
df["nota"] = pd.to_numeric(df["nota"], errors="coerce")

print("\nDataFrame convertido (tipo de dato de nota:", df["nota"].dtype, "):")
print(df)

# Cuento cuántos valores quedaron como NaN tras la conversión
nulos_nota = df["nota"].isna().sum()
print("\nCantidad de valores NaN tras la conversión:", nulos_nota)