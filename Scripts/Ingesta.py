import pandas as pd
import logging
import uuid

ruta_archivo = 'Data/abandono_escolar_dataset.csv'

# Configuración básica de logging
logging.basicConfig(
    level=logging.INFO, 
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("Logs/Trazabilidad_Ingesta.log"),
        logging.StreamHandler()
    ]
)

def ingesta_datos(ruta_archivo):
    run_id = str(uuid.uuid4())  # Generar un ID único para esta ejecución
    logging.info(f'RUN_ID: {run_id} - Iniciando proceso de ingesta de datos desde: {ruta_archivo}')

    try:
        df = pd.read_csv(ruta_archivo)
        num_filas = len(df)
        columnas = list(df.columns)
        print("Ingesta de datos completada exitosamente.")

        logging.info(f'RUN_ID: {run_id} - Ingesta exitosa. Número de filas: {num_filas}, Columnas: {columnas}')

        if df.empty:
            logging.warning(f'RUN_ID: {run_id} - ALERTA: El DataSet no contiene datos.')
        else:
            logging.info(f'RUN_ID: {run_id} - Ingesta completada con éxito.')
        return df
    except FileNotFoundError:
        logging.error(f'RUN_ID: {run_id} - Error no se encontró el archivo: {ruta_archivo}')
    except Exception as e:
        logging.error(f'RUN_ID: {run_id} - Error crítico: {str(e)}')

def clean_data(df):
    cleanData = df.dropna()
    return cleanData

if __name__ == "__main__":
    df = ingesta_datos(ruta_archivo)
    if df is not None:
        df_final = clean_data(df)
        df_final.to_csv('Data/abandono_escolar_dataset_limpio.csv', index=False)
        print("Datos limpios guardados exitosamente")
