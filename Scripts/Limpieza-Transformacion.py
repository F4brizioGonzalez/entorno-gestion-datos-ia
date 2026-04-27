import pandas as pd
import numpy as np
import logging

ruta_archivo = 'Data/ventas_sucias.csv'

# Configuración básica de logging
logging.basicConfig(
    level=logging.INFO, 
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("Logs/Trazabilidad_Limpieza.log"),
        logging.StreamHandler()
    ]
)

def Limpieza_Datos(ruta_archivo):

    logging.info(f"Iniciando limpieza de datos desde: {ruta_archivo}")

    try:
        df = pd.read_csv(ruta_archivo)

        # Limpiar datos duplicados
        df = df.drop_duplicates()

        # 1. Limpiar columna de nombre que no contenga caracteres no alfabéticos y eliminar espacios
        df['nombre'] = df['nombre'].str.replace(',','').str.strip()
        df['nombre'] = df['nombre'].replace('', 'Desconocido')
        df = df.dropna(subset=['nombre'])

        # 2. Limpiar columna de edad, convertir a numérico y eliminar valores no válidos
        df['edad'] = pd.to_numeric(df['edad'], errors='coerce')
        df.loc[(df['edad'] < 0) | (df['edad'] > 100), 'edad'] = np.nan

        # 3. Limpiar ciudad, eliminar espacios y convertir a minúsculas
        df['ciudad'] = df['ciudad'].str.strip().str.lower()

        # 4. Limpiar y Convertir fecha
        df['fecha_compra'] = pd.to_datetime(df['fecha_compra'], format='mixed', dayfirst=True)

        # 5. Limpiar metodo_pago y monto eliminando espacios y convertiendo a formato adecuado
        df['metodo_pago'] = df['metodo_pago'].str.strip().str.capitalize()
        df['monto'] = pd.to_numeric(df['monto'], errors='coerce')

        # 6. Rellenar Nulos en edad con la media y en monto con la mediana, luego convertir edad a entero
        df['edad'] = df['edad'].fillna(df['edad'].mean()).astype(int)
        df['monto'] = df['monto'].fillna(df['monto'].median())

        logging.info("Limpieza de datos completada exitosamente.")

        return df
    except Exception as e:
        print(f"Error al limpiar los datos: {e}")
        return None
    
if __name__ == "__main__":
    df_limpio = Limpieza_Datos(ruta_archivo)
    if df_limpio is not None:
        df_limpio.to_csv('Data/ventas_limpias.csv', index=False)
        print("Datos limpios guardados en 'ventas_limpias.csv'")
