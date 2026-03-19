import pandas as pd
import os

input_path = 'data/processed.csv'
output_path = 'data/transformed.csv'

try:
    
    os.makedirs('data', exist_ok=True)

    df = pd.read_csv(input_path)

    print(" Transformando datos...")

    # 1. Eliminar valores nulos
    df.dropna(inplace=True)

    # 2. Convertir fechas 
    df['Date of Admission'] = pd.to_datetime(df['Date of Admission'], errors='coerce')
    df['Discharge Date'] = pd.to_datetime(df['Discharge Date'], errors='coerce')

    # Elimina fechas inválidas
    df.dropna(subset=['Date of Admission', 'Discharge Date'], inplace=True)

    # 3. Crear nueva columna 
    df['Stay Duration'] = (df['Discharge Date'] - df['Date of Admission']).dt.days

    # 4. Filtrar datos inválidos
    df = df[df['Billing Amount'] > 0]

    # 5. Redondear montos
    df['Billing Amount'] = df['Billing Amount'].round(2)

    print(" Transformación completada")
    print(df.head())

    # Guardar archivo
    df.to_csv(output_path, index=False)
    print("Archivo guardado: transformed.csv")

except Exception as e:
    print("Error:", e)