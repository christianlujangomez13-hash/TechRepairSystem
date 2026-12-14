import json
from urllib.request import urlopen
from urllib.error import URLError, HTTPError


def consultar_api_local():

    url = "http://127.0.0.1:5001/api/estado"

    print("\n================================")
    print(" TECHREPAIR - API REST PROPIA")
    print("================================")

    try:

        with urlopen(url, timeout=5) as respuesta:

            datos = json.loads(respuesta.read().decode("utf-8"))

            print("\nConexion con API REST exitosa.")
            print("Servicio:", datos["servicio"])
            print("Estado:", datos["estado"])
            print("Tecnologia:", datos["tecnologia"])

    except HTTPError as error:

        print("Error HTTP:", error.code)

    except URLError as error:

        print("No se pudo conectar con la API local.")
        print("Verifica que el servidor Flask este iniciado.")
        print("Detalle:", error.reason)

    except Exception as error:

        print("Error inesperado:", error)


def consultar_servicio_externo():

    url = "https://jsonplaceholder.typicode.com/posts/1"

    print("\n================================")
    print(" TECHREPAIR - API EXTERNA")
    print("================================")

    try:

        with urlopen(url, timeout=10) as respuesta:

            datos = json.loads(respuesta.read().decode("utf-8"))

            print("\nConexion con API externa exitosa.")
            print("\nDatos recibidos:")
            print("ID:", datos["id"])
            print("Usuario:", datos["userId"])
            print("Titulo:", datos["title"])
            print("Contenido:", datos["body"])

    except HTTPError as error:

        print("Error HTTP:", error.code)

    except URLError as error:

        print("Error de conexion:", error.reason)

    except Exception as error:

        print("Error inesperado:", error)


def menu_servicios_web():

    while True:

        print("\n================================")
        print("     SERVICIOS WEB TECHREPAIR")
        print("================================")
        print("1. Consultar API REST propia")
        print("2. Consultar API externa")
        print("3. Regresar al menu principal")
        print("================================")

        opcion = input("Selecciona una opcion: ")

        if opcion == "1":

            consultar_api_local()

        elif opcion == "2":

            consultar_servicio_externo()

        elif opcion == "3":

            break

        else:

            print("\nOpcion incorrecta.")


if __name__ == "__main__":

    menu_servicios_web()
