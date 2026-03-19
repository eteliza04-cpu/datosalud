import pandas as pd
import os

input_path = 'data/transformed.csv'
output_csv = 'data/final.csv'
output_excel = 'data/final.xlsx'

try:
    os.makedirs('data', exist_ok=True)

    df = pd.read_csv(input_path)

    print(" Analizando datos...")

    # Promedio por hospital
    avg_by_hospital = df.groupby('Hospital')['Billing Amount'].mean()
    print("\n Promedio por hospital:")
    print(avg_by_hospital.head())

    # Promedio de estancia
    avg_stay = df['Stay Duration'].mean()
    print(f"\n Promedio estancia: {avg_stay:.2f} días")

    # Guardar CSV
    df.to_csv(output_csv, index=False)

    #  Guardar Excel
    df.to_excel(output_excel, index=False)

    print("\n Archivos generados:")
    print("✔️ final.csv")
    print("✔️ final.xlsx")

except Exception as e:
    print(" Error:", e)