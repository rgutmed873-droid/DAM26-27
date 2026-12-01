import pandas as pd

# Creo el DataFrame a partir de un diccionario nuevo sin ningún archivo
productos = pd.DataFrame({
    "nombre": ["Teclado", "Ratón", "Monitor", "Auriculares", "Webcam"],
    "precio": [29.99, 15.50, 189.00, 45.00, 59.95],
    "stock": [12, 30, 8, 20, 15]
})

# Muestro la tabla al completo
print(productos)

# Aquí muestro las columnas y también el tipo de dato
print("\nColumnas:", productos.columns)
print("\nTipos de datos:")
print(productos.dtypes)