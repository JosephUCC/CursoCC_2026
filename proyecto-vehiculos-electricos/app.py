import matplotlib.pyplot as plt

from datos import preparar_datos

from analisis import resumen_general
from analisis import filtrar_provincia
from analisis import recargas_por_centro
from analisis import consumo_por_provincia
from analisis import resumen_nivel_consumo
from analisis import recargas_por_provincia

from graficar import grafico_consumo_por_provincia
from graficar import grafico_nivel_consumo
from graficar import grafico_recargas_por_centro

NOMBRE_SISTEMA = 'Sistema de análisis de recargas de vehículos eléctricos'

def main():
    df = preparar_datos()
    if df is None:
        input("Cerrando el sistema porque no se pudo cargar los datos. Presione Enter para salir...")
    else:
        print(f'Bienvenido al {NOMBRE_SISTEMA}')
        while True:
            print("\nMenu: ")
            print("1. Resumen general")
            print("2. Cantidad de recargas por centro")
            print("3. Consumo de energia por provincia")
            print("4. Resumen del nivel de consumo")
            print('5. Cantidad de recargas por provincia')
            print("6. Consultar registros por provincia")
            print("7. Grafico de recargas por centro")
            print('8. Grafico de consumo por provincia')
            print("9. Grafico del nivel de consumo")
            print('0. Salir')
            try:
                opcion = int(input('Porfavor seleccione una opcion: '))
            except ValueError:
                print('Porfavor ingrese un numero entero.')
                continue
            if opcion == 1:
                resultado = resumen_general(df)
                print('Resumen General.')
                print(f'Total de registros: {resultado['total_registros']}')
                print(f'Consumo Total: {resultado['consumo_total']} kwh')
                print(f'Consumo promedio: {resultado['consumo_promedio']} %')
                print(f'Consumo maximo: {resultado['consumo_maximo']}')
                print(f'Importe Total: ₡{resultado['importe_total']:.2f}')
                print(f'Importe Promedio: ₡{resultado['importe_promedio']:.2f}')
                print(f'Recargas con consumo: {resultado['recargas_con_consumo']}')
                print(f'Recargas sin consumo: {resultado['recargas_sin_consumo']}')
            elif opcion == 2:
                resultado = recargas_por_centro(df)
                for centro,cantidad in resultado.items():
                    print(f'Centro: {centro} - Cantidad Recargas: {cantidad}')
            elif opcion == 3:
                resultado = consumo_por_provincia(df)
                for provincia,consumo in resultado.items():
                    print(f'{provincia} - Consumo: {round(consumo,2)} kWh')
            elif opcion == 4:
                resultado = resumen_nivel_consumo(df)
                for nivel,cantidad in resultado.items():
                    print(f'{nivel}: {cantidad} recargas.')
            elif opcion == 5:
                resultado = recargas_por_provincia(df)
                for provincia, cantidad in resultado.items():
                    print(f'Provincia: {provincia} - Cantidad de recargas: {cantidad}')
            elif opcion == 6:
                print(f'registros disponibles: {len(df)}')
                provincia = input('Ingrese la provincia que desea consultar: ').strip().upper()
                if provincia == 'SAN JOSE':
                    provincia = 'SAN JOSÉ'
                resultado = filtrar_provincia(df, provincia)
                if resultado.empty:
                    print('No se han encontrado registros de esa provincia')
                else:
                    filtro = resultado[['Provincia', 'Cantón', 'Centro de recarga', 'Consumo de energía', 'costoTotal', 'nivelConsumo']]
                    print(f'Total de registros: {len(resultado)}')
                    print(filtro)

            elif opcion == 7:
                resultado = grafico_recargas_por_centro(df,'grafico_recargas_por_centro.png')
                plt.show()
                print('Imagen guardada correctamente.')
            elif opcion == 8:
                resultado = grafico_consumo_por_provincia(df,'grafico_consumo_por_provincia.png')
                plt.show()
                print('Imagen guardada correctamente.')
            elif opcion == 9:
                resultado = grafico_nivel_consumo(df,'grafico_nivel_consumo.png')
                plt.show()
                print('Imagen guardada correctamente.')
            elif opcion == 0:
                input('Saliendo del sistema. Precione Enter para cerrar.')
                break
            else:
                print('Opcion no valida, por favor intente de nuevo.')

if __name__ == "__main__":
    main()