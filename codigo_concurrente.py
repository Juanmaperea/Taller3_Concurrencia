# DESARROLLO CÓDIGO CONCURRENTE:

# SE IMPORTAN LAS LIBRERÍAS NECESARIAS:
import threading # Con esta librería se implementan los hilos de procesos.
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

    # SE DEFINE LA EJECUCIÓN CONCURRENTE:
    print("=== Descargas concurrentes ===")

    # SE TOMA EL TIEMPO DE INICIO DE LA EJECUCIÓN:
    inicio = time.time()

    # SE CREA UNA LISTA PARA ALMACENAR LOS HILOS DE PROCESOS:
    hilos = []

    # SE ASIGNA UN HILO DE PROCESO POR CADA ARCHIVO A SIMULAR DEFINIDO ANTERIORMENTE:
    for nombre, t in archivos:
        hilo = threading.Thread(target=descargar_archivo, args=(nombre, t)) # Con esti se asignan los hilos.
        hilos.append(hilo) # Con esto se almacenan los hilos en la lista de hilos.
        hilo.start() # Con esto se da inicio a la ejecución de los hilos.

    # SE ESPERA A QUE LOS HILOS HAYAN TERMINADO:
    for hilo in hilos:
        hilo.join()

    # SE TOMA EL TIEMPO DE FINALIZACIÓN DE LA EJECUCIÓN:
    fin = time.time()

    # SE IMPRIME EL TIEMPO TOTAL DE EJECUCIÓN:
    print(f"Tiempo total concurrente: {fin - inicio:.2f} segundos\n")

# BLOQUE PARA EJECUTAR EL CÓDIGO:
if __name__ == "__main__":
    main()
    