import socket


HOST = "127.0.0.1"
PUERTO = 5000


def iniciar_cliente():

    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        cliente.connect((HOST, PUERTO))

        print("================================")
        print("    TECHREPAIR - CLIENTE SOCKET")
        print("================================")
        print("Conectado al servidor correctamente.")
        print("Escribe un mensaje para enviarlo.")
        print("Escribe 'salir' para terminar.\n")

        while True:

            mensaje = input("Tu mensaje: ")

            cliente.sendall(mensaje.encode("utf-8"))

            respuesta = cliente.recv(1024).decode("utf-8")

            print("\nRespuesta del servidor:", respuesta)

            if mensaje.lower() == "salir":
                break

    except ConnectionRefusedError:
        print("No se pudo conectar. Verifica que el servidor este iniciado.")

    finally:
        cliente.close()
        print("\nCliente finalizado.")


if __name__ == "__main__":
    iniciar_cliente()
