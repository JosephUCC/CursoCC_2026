"""FILTRO 1 · GUIADO — Cargar y mirar los datos
Escriba usted cada línea mientras el docente la explica.

PASOS
  1. Importe pandas con el alias pd.
  2. Cree RUTA (vea abajo) y lea ese archivo en la variable datos.
  3. Muestre las primeras 5 filas (head).
  4. Muestre las últimas 3 filas (tail).
  5. Muestre cuántas filas y columnas hay (shape).
  6. Muestre la lista de nombres de las columnas (columns).

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Ejecute:  python 1_guiados/f1_guiado.py
Compruebe: python verificar.py g1
"""

# Escriba TODO su código debajo de esta línea

from pathlib import Path

import pandas as pd

"""EXPLICACION: Path(__file__) es la ruta del archivo actual. 
Path(__file__).parent es la carpeta que contiene este archivo.
/ "nacimientos_defunciones.csv" añade el nombre del archivo a 
esa carpeta.
"""
DATOS = Path(__file__).parent / "nacimientos_defunciones.csv"
"""EXPLICACION: pd.read_csv() lee un archivo CSV y lo convierte en 
un DataFrame de pandas.
Un DataFrame es una estructura de datos bidimensional, como una tabla,
que tiene filas y columnas. Cada columna puede tener un tipo de
dato diferente (números, texto, fechas, etc.)."""
datos = pd.read_csv(DATOS)
print('\nprimeras 5 filas del DataFrame:')
print(datos.head(5))  #head es un método que muestra las primeras n filas de un DataFrame.
print('\núltimas 3 filas del DataFrame:')
print(datos.tail(3))  #tail es un método que muestra las últimas n filas de un DataFrame.
print('\nnúmero de filas y columnas del DataFrame:')
print(datos.shape)  #shape es un atributo que devuelve una tupla con el número de filas y columnas del DataFrame.
print('\nnombres de las columnas del DataFrame:')
print(datos.columns)  #columns es un atributo que devuelve un objeto Index con los nombres de las columnas del DataFrame.