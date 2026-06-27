from faker import Faker
import pandas as pd
import random

fake = Faker()

productos = {
    "Laptop": 1200,
    "Monitor": 300,
    "Teclado": 50,
    "Mouse": 20,
    "Auriculares": 80
}

ciudades = [
    "Panama",
    "Colon",
    "David",
    "Santiago",
    "Chitre"
]

datos = []

for _ in range(50000):

    producto = random.choice(list(productos.keys()))

    datos.append({
        "fecha": fake.date_between(
            start_date="-1y",
            end_date="today"
        ),
        "producto": producto,
        "cantidad": random.randint(1, 10),
        "precio_unitario": productos[producto],
        "ciudad": random.choice(ciudades)
    })

df = pd.DataFrame(datos)

df.to_csv("ventas.csv", index=False)

print("Archivo ventas.csv generado")