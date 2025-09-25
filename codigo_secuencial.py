# DESARROLLO CÓDIGO SECUENCIAL:

# SE IMPORTAN LAS LIBRERÍAS NECESARIAS:
import time # Con esta librería se mide el tiempo de ejecución.
import random # Con esta librería se generan números aleatorios.

# SE CREA UNA FUNCIÓN PARA SIMULAR LA DESCARGA DE ARCHIVOS:
def descargar_archivo(nombre, tiempo_descarga):
    print(f"Iniciando descarga: {nombre} (tardará {tiempo_descarga:.2f}s)")
    time.sleep(tiempo_descarga)  # Con esto se pausa la ejecución el tiempo ingresado como parámetro, simulando la descarga.
    print(f"Descarga finalizada: {nombre}")

# SE DEFINE LA FUNCIÓN PRINCIPAL DONDE SE EJECUTA TODO:
def main():

    # SE DEFINE UNA SEMILLA DE ALEATORIEDAD PARA PODER REPRODUCIR RESULTADOS CON DIFERENTES MÉTODOS:
    random.seed(42)

    # SE CREA UNA LISTA DE TUPLAS QUE SIMULARÁN LOS ARCHIVOS CON SUS RESPECTIVOS TIEMPOS DE EJECUCIÓN:
    archivos = [
        ("archivo1.zip", random.uniform(2, 5)), # Con esto de random.uniform, se genera un valor aleatorio entre los dos ingresados como parámetros.
        ("archivo2.iso", random.uniform(4, 7)),
        ("archivo3.mp4", random.uniform(3, 6)),
        ("archivo4.pdf", random.uniform(1, 4)),
    ]

    # SE DEFINE LA EJECUCIÓN SECUENCIAL:
    print("\n=== Descargas secuenciales ===")

    # SE TOMA EL TIEMPO DE INICIO DE LA EJECUCIÓN:
    inicio = time.time()

    # SE EJECUTA UNA POR UNA LAS SIMULACIONES DE DESCARGAS DE LOS ARCHIVOS:
    for nombre, t in archivos:
        descargar_archivo(nombre, t)

    # SE TOMA EL TIEMPO DE FINALIZACIÓN DE LA EJECUCIÓN:
    fin = time.time()

    # SE IMPRIME EL TIEMPO TOTAL DE EJECUCIÓN:
    print(f"Tiempo total secuencial: {fin - inicio:.2f} segundos\n")

# BLOQUE PARA EJECUTAR EL CÓDIGO:
if __name__ == "__main__":
    main()
    