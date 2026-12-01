import pandas as pd

# Creo el DataFrame
productos = pd.DataFrame({
    "nombre": ["Teclado", "Ratón", "Monitor", "Auriculares", "Webcam"],
    "precio": [29.99, 15.50, 189.00, 45.00, 59.95],
    "stock": [12, 30, 8, 20, 15]
})

# Selecciono las dos primeras filas usando iloc
dos_primeras = productos.iloc[0:2]
print("Dos primeras filas (iloc):")
print(dos_primeras)

# Selecciono los productos que tengan un stock superior a 10 usando loc
stock_alto = productos.loc[productos["stock"] > 10]
print("\nProductos con stock superior a 10 (loc):")
print(stock_alto)