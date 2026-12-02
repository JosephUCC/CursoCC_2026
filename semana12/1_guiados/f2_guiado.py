"""FILTRO 2 · GUIADO — Columnas y cálculos

PASOS
  1. Importe pandas y cargue el CSV en datos.
  2. Guarde la columna "Nacimientos" en nacimientos (un par de corchetes: una columna).
  3. Guarde en tabla las columnas "Año" y "Nacimientos" (doble corchete: una tabla).
  4. Guarde en promedio_nacimientos el promedio de nacimientos.
  5. Guarde en max_nacimientos el valor más alto.
  6. Muestre tabla.head(), el promedio con 2 decimales y el máximo.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py g2
"""

# Escriba TODO su código debajo de esta línea
from pathlib import Path

import pandas as pd

DATOS = Path(__file__).parent / "nacimientos_defunciones.csv"
datos = pd.read_csv(DATOS)

nacimientos = datos["Nacimientos"]  #serie de nacimientos para el calculo del promedio y máximo. Una serie es un objeto unidimensional de pandas, como una columna de una tabla.
tabla = datos[["Año", "Nacimientos"]]  #una tabla es un DataFrame con doble corchete.
promedio_nacimientos = nacimientos.mean()  #mean() devuelve el promedio de los valores de la columna 'Nacimientos'.
max_nacimientos = nacimientos.max()  #max() devuelve el valor máximo de la columna 'Nacimientos'.

print('\nTabla con las columnas "Año" y "Nacimientos":')
print(tabla.head())  #head() devuelve las primeras n filas del DataFrame.
print('\nPromedio de nacimientos:')
print(f'promedio nacimientos: {promedio_nacimientos:.2f}')
print(f'maximo de nacimientos: {max_nacimientos}')