# Lee los CSV que dejó Java y revisa si Python obtuvo lo mismo.
# La guía no lo pide: es una comprobación extra de que los dos programas hacen el mismo experimento.
import csv
import os

TOLERANCIA = 1e-8       # diferencia aceptada: los CSV guardan 12 decimales y el redondeo cambia el último


# Devuelve las filas del CSV (cada fila es un diccionario columna -> texto), o None si no hay archivo o datos
def leer_csv(ruta):
    if not os.path.exists(ruta):
        return None
    with open(ruta, encoding="utf-8", newline="") as archivo:
        filas = list(csv.DictReader(archivo))       # la primera línea del CSV da los nombres de columna
    if not filas:
        return None
    return filas


# Dice si dos números son iguales salvo una diferencia muy pequeña (relativa al tamaño de los números)
def casi_iguales(a, b):
    return abs(a - b) < TOLERANCIA * max(1.0, abs(a), abs(b))


# Devuelve una fila por distribución: (nombre, ¿mismos conteos?, ¿misma media y varianza?, ¿mismo histograma?)
def comparar(muestras, histogramas, filas_medidas, filas_histogramas):
    resultado = []
    for muestra, histograma in zip(muestras, histogramas):
        clave = muestra.distribucion.clave
        conteos = False
        medidas = False
        # Se busca la fila de Java de esta distribución
        for fila in filas_medidas:
            if fila["distribucion"] == clave:
                # Los conteos son enteros: tienen que ser exactamente iguales
                conteos = (int(fila["n"]) == muestra.n and int(fila["intentos"]) == muestra.conteo.intentos
                           and int(fila["aceptados"]) == muestra.conteo.aceptados)
                # La media y la varianza son decimales: se comparan con tolerancia
                medidas = (casi_iguales(muestra.media, float(fila["media"]))
                           and casi_iguales(muestra.varianza, float(fila["varianza"])))
        # Las frecuencias de Java de esta distribución, en orden, contra las de Python
        frecuencias_java = [int(fila["frecuencia"]) for fila in filas_histogramas
                            if fila["distribucion"] == clave]
        mismo_histograma = frecuencias_java == histograma.frecuencias
        resultado.append((muestra.distribucion.nombre, conteos, medidas, mismo_histograma))
    return resultado
