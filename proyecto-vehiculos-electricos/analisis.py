

def resumen_general(df):
    resultado = {
        'total_registros': len(df),
        'consumo_total': round(df['Consumo de energía'].sum(),2),
        'consumo_promedio': round(df['Consumo de energía'].mean(),2),
        'consumo_maximo': float(df['Consumo de energía'].max()),
        'importe_total': round(df['costoTotal'].sum()),
        'importe_promedio': round(df['costoTotal'].mean()),
        'recargas_con_consumo': (df['estadoRecarga'] == 'Con consumo').sum(),
        'recargas_sin_consumo': (df['estadoRecarga'] == 'Sin consumo').sum()
    }
    return resultado

def filtrar_provincia(df,provincia):
    """
    Filtramos los datos por provincia que el usuario solicite
    """
    filtro = df['Provincia'] == provincia
    return df[filtro]

def recargas_por_provincia(df):
    #contamos cuantas veces sale cada recarga por provincia con value counts
    recarga_provincia = df['Provincia'].value_counts()
    return recarga_provincia

def recargas_por_centro(df):
    """
    Obtenemos cuantas recargas hay registradas por centro
    """
    ##contamos cuantas veces sale cada centro con value_counts
    centro_recarga = df['Centro de recarga'].value_counts()
    return centro_recarga

def consumo_por_provincia(df):
    """
    Agrupamos por provincia los consumos de energia
    """
    consumo = df.groupby('Provincia')['Consumo de energía'].sum()
    return consumo

def resumen_nivel_consumo(df):
    """
    Obtenemos los niveles de consumo clasificandolos por grupo
    """
    niveles = df['nivelConsumo'].value_counts()
    return niveles




if __name__ == "__main__":
    from datos import preparar_datos

    tabla = preparar_datos()

    if tabla is None:
        print('La fuente de datos esta vacia.')
    else:
        print(resumen_general(tabla))
        provincia_filtrada = filtrar_provincia(tabla,'ALAJUELA')
        print(provincia_filtrada[['Provincia', 'Cantón', 'Consumo de energía','nivelConsumo']])
        centros = recargas_por_centro(tabla)
        print(centros)
        consumo = consumo_por_provincia(tabla)
        print(consumo)
        nivel_del_consumo = resumen_nivel_consumo(tabla)
        print(nivel_del_consumo)
