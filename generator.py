import pandas as pd
import random
from faker import Faker

# Inicializamos Faker
fake = Faker()

# Número de registros
num_registros = 20000

# Opciones definidas
generos = ["Masculino", "Femenino", "Otro"]
redes_sociales = ["Facebook", "Instagram", "TikTok"]
areas_especializacion = [
    "Inteligencia Artificial",
    "Desarrollo Web",
    "Ciberseguridad",
    "Ciencia de Datos",
    "Desarrollo de Videojuegos",
    "No lo sé aún"
]
cafe_opciones = ["Sí", "No"]

# Generación de datos
data = []
for _ in range(num_registros):
    genero = random.choice(generos)
    edad = random.randint(15, 60)  # rango de edades
    tiempo_redes = round(random.uniform(0.5, 6.0), 1)  # horas promedio al día
    red_fav = random.choice(redes_sociales)
    gusta_cafe = random.choice(cafe_opciones)
    area = random.choice(areas_especializacion)

    data.append([genero, edad, tiempo_redes, red_fav, gusta_cafe, area])

# Crear DataFrame
df = pd.DataFrame(data, columns=[
    "Genero",
    "Edad",
    "Tiempo Promedio en Redes Sociales",
    "Red Social Favorita",
    "Te gusta el Café",
    "Area de especialización"
])

# Exportar a CSV
df.to_csv("dataset_faker.csv", index=False, encoding="utf-8-sig")

print("✅ CSV generado con 15,000 registros: dataset_faker.csv")
