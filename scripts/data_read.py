import pandas as pd

import os

input_path = 'C:/Users/etelmith/Downloads/DATOSALUD/data/Healthcare_dataset.csv'
output_path = 'data/processed.csv'

try:
    os.makedirs('data', exist_ok=True)

    df = pd.read_csv(input_path)

    print(" Datos cargados correctamente")
    print("Filas y columnas:", df.shape)
    print(df.head())

    df.to_csv(output_path, index=False)
    print("Archivo guardado: processed.csv")

except Exception as e:
    print("Error:", e)