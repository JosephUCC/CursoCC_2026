"""FILTRO 1 · RETO — Ahora usted
Cargue el CSV en la variable datos y cree estas variables:

  total_filas   cantidad de registros
  primer_anio   el año más antiguo
  ultimo_anio   el año más reciente
  ultimos       tabla con los últimos 5 registros

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Muestre las cuatro con print. Calcule todo: no escriba los números a mano.
RESULTADO ESPERADO: total_filas es 75.

Compruebe: python verificar.py r1
"""

# Escriba TODO su código debajo de esta línea
from pathlib import Path

import pandas as pd

DATOS = Path(__file__).parent / "nacimientos_defunciones.csv"
datos = pd.read_csv(DATOS)


print('\nCantidad de registros:')
print(len(datos))  #len() devuelve el número de filas del DataFrame.
total_filas = len(datos)
primer_anio = datos['Año'].min()  #min() devuelve el valor mínimo de la columna 'Año'.
ultimo_anio = datos['Año'].max()  #max() devuelve el valor máximo de la columna 'Año'.
ultimos = datos.tail(5)  #tail() devuelve las últimas n filas del DataFrame.
print(f'primer año: {primer_anio}')
print(f'ultimo año: {ultimo_anio}')
print(f'ultimos: {ultimos}')
