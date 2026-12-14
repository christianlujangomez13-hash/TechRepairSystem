import threading
import time


def tarea_diagnostico():

    for i in range(1, 6):

        print(f"[HILO 1] Ejecutando diagnostico: {i}/5")
        time.sleep(1)

    print("[HILO 1] Diagnostico finalizado.")


def tarea_mantenimiento():

    for i in range(1, 6):

        print(f"[HILO 2] Procesando mantenimiento: {i}/5")
        time.sleep(1)

    print("[HILO 2] Mantenimiento finalizado.")


def ejecutar_hilos():

    print("\n================================")
    print("   TECHREPAIR - THREADS")
    print("================================")

    hilo1 = threading.Thread(target=tarea_diagnostico)
    hilo2 = threading.Thread(target=tarea_mantenimiento)

    print("\nIniciando los dos hilos...\n")

    hilo1.start()
    hilo2.start()

    hilo1.join()
    hilo2.join()

    print("\nAmbos hilos terminaron correctamente.")


if __name__ == "__main__":

    ejecutar_hilos()
