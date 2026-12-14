import socket


HOST = "127.0.0.1"
PUERTO = 5000


def iniciar_servidor():

    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    servidor.bind((HOST, PUERTO))

    servidor.listen(1)

    print("================================")
    print("   TECHREPAIR - SERVIDOR SOCKET")
    print("================================")
    print(f"Servidor escuchando en {HOST}:{PUERTO}")
    print("Esperando conexion del cliente...")

    try:
        conexion, direccion = servidor.accept()

        with conexion:
            print(f"\nCliente conectado: {direccion}")

            while True:

                mensaje = conexion.recv(1024)

                if not mensaje:
                    break

                texto = mensaje.decode("utf-8")

                print("\nMensaje recibido:", texto)

                respuesta = "Servidor TechRepair recibio: " + texto

                conexion.sendall(respuesta.encode("utf-8"))

                if texto.lower() == "salir":
                    break

    finally:
        servidor.close()
        print("\nServidor finalizado.")


if __name__ == "__main__":
    iniciar_servidor()
