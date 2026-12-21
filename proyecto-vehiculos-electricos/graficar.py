import matplotlib.pyplot as plt

from analisis import recargas_por_centro
from analisis import consumo_por_provincia
from analisis import resumen_nivel_consumo

def grafico_recargas_por_centro(datos,archivo):
    #obtenemos los datos necesarios
    centros = recargas_por_centro(datos)
    plt.figure()#crea imagen nueva e independiente
    ejes = centros.plot(
        title='Cantidad de recargas por centro',
        xlabel='Centro de recarga',
        ylabel='Cantidad de recargas',
        kind='bar',#indicamos el tipo de grafico (barras)
        legend=False)
    ejes.bar_label(ejes.containers[0])#valor exacto por barra
    plt.tight_layout()#ajustamos los espacios del grafico
    plt.savefig(archivo)#guardamos la imagen
    return ejes

def grafico_consumo_por_provincia(datos,archivo):
    resultado = consumo_por_provincia(datos)
    plt.figure()#crea imagen nueva e independiente
    ejes = resultado.plot(
        title='Consumo de energia por provincia',
        xlabel='Consumo de energia (kWh)',
        ylabel='Provincia',
        kind='barh',
        legend=False)
    ejes.bar_label(ejes.containers[0])#valor exacto por barra
    plt.tight_layout()#ajustamos los espacios del grafico
    plt.savefig(archivo)#guardamos la imagen
    return ejes

def grafico_nivel_consumo(datos,archivo):
    resultado = resumen_nivel_consumo(datos)
    plt.figure()#crea imagen nueva e independiente
    ejes = resultado.plot(
        title='Distribucion del nivel de consumo',
        ylabel='',
        kind='pie',
        legend=True,
        autopct='%1.1f%%'#con esto se muestran los porcentajes
    )
    plt.tight_layout()#ajustamos los espacios del grafico
    plt.savefig(archivo)#guardamos la imagen
    return ejes

if __name__ == "__main__":
    from datos import preparar_datos

    tabla = preparar_datos()
    if tabla is None:
        print('Datos no encontrados.')
    else:
        grafico_recargas_por_centro(tabla,'grafico_recargas_centro.png')
        grafico_consumo_por_provincia(tabla,'grafico_consumo_provincia.png')
        grafico_nivel_consumo(tabla,'grafico_nivel_consumo')
