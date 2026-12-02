"""FILTRO 2 · RETO — Las defunciones
Cargue el CSV en datos y cree:

  tabla_defunciones      tabla con las columnas "Año" y "Defunciones"
  total_defunciones      suma de todas las defunciones
  promedio_defunciones   promedio
  max_defunciones        valor más alto
  min_defunciones        valor más bajo

Muestre los resultados con un mensaje claro para cada uno.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py r2
"""

# Escriba TODO su código debajo de esta línea
from pathlib import Path

import pandas as pd

DATOS = Path(__file__).parent / "nacimientos_defunciones.csv"
datos = pd.read_csv(DATOS)

tabla_defunciones = datos[['Año','Defunciones']]
total_defunciones = datos['Defunciones'].sum()
promedio_defunciones = datos['Defunciones'].mean()
max_defunciones = datos['Defunciones'].max()
min_defunciones = datos['Defunciones'].min()

print("\nTabla de datos")
print(tabla_defunciones.head())
print(f'\nTotal defunciones: {total_defunciones}')
print(f'\nPromedio defunciones: {promedio_defunciones:.2f}')
print(f'\nValor mas alto: {max_defunciones}')
print(f'\nValor mas bajo: {min_defunciones}')



