from pathlib import Path

import pandas as pd

RUTA = Path(__file__).parent / "Datos_Abiertos_ARESEP_Registro_de_Recargas_de_Vehículos_Eléctricos_en_Centros_de_Carga_3-101-000046.csv"
LIMITE_CONSUMO_BAJO = 20
LIMITE_CONSUMO_MEDIO = 40


def cargar_datos(ruta):
    try:
        df = pd.read_csv(ruta)
        return df
    except FileNotFoundError:
        print(f'Error: no se pudo encontrar el archivo {ruta}')
        return None

def agregar_columnas(datos):
    nuevo_df = datos.copy()
    nuevo_df['costoTotal'] = nuevo_df['Importe en colones'] + nuevo_df['IVA']
    nuevo_df['estadoRecarga'] = 'Con consumo'
    nuevo_df.loc[nuevo_df['Consumo de energía'] == 0, 'estadoRecarga'] = 'Sin consumo'
    nuevo_df.loc[nuevo_df['Consumo de energía'] > LIMITE_CONSUMO_MEDIO, 'nivelConsumo'] = 'Alto'
    nuevo_df.loc[nuevo_df['Consumo de energía'] <= LIMITE_CONSUMO_MEDIO,'nivelConsumo'] = 'Medio'
    nuevo_df.loc[nuevo_df['Consumo de energía'] <= LIMITE_CONSUMO_BAJO,'nivelConsumo'] = 'Bajo'
    nuevo_df.loc[nuevo_df['Consumo de energía'] == 0, 'nivelConsumo'] = 'Sin consumo'
    return nuevo_df


def preparar_datos():
    datos = cargar_datos(RUTA)
    if datos is None:
        return None
    else:
        return agregar_columnas(datos)


if __name__ == "__main__":
    datos_preparados = preparar_datos()

    if datos_preparados is not None:
        print("Archivo a leer:", RUTA)
        print("Cantidad de registros:", len(datos_preparados))
        print(datos_preparados['estadoRecarga'].value_counts())
        print(datos_preparados['nivelConsumo'].value_counts())
        #pruebas previas
        #print(datos_preparados.head().round(2))
        #print(datos_preparados.isnull().sum()) #revisamos si hay datos nulos
        #print(datos_preparados.duplicated().sum()) #revisamos si hay datos duplicados
        #print("Prueba de archivo inexistente:")
        #cargar_datos("archivo_inexistente.csv")
    else:
        print('Error al preparar los datos')