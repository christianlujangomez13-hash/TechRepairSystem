from login import Login

from modulos.clientes import menu_clientes
from modulos.equipos import menu_equipos
from modulos.ordenes import menu_ordenes

from sockets.cliente import iniciar_cliente
from servicios.api_externa import menu_servicios_web
from utilidades.hilos import ejecutar_hilos


def mostrar_menu():

    while True:

        print("\n========================================")
        print("           TECHREPAIR SYSTEM")
        print("          MENU PRINCIPAL")
        print("========================================")
        print("1. Gestionar clientes")
        print("2. Gestionar equipos")
        print("3. Gestionar ordenes de servicio")
        print("4. Comunicacion mediante sockets")
        print("5. Consultar servicios web")
        print("6. Ejecutar tareas con hilos")
        print("7. Salir")
        print("========================================")

        opcion = input("Selecciona una opcion: ")

        if opcion == "1":

            menu_clientes()

        elif opcion == "2":

            menu_equipos()

        elif opcion == "3":

            menu_ordenes()

        elif opcion == "4":

            print("\nIniciando comunicacion mediante sockets...")
            iniciar_cliente()

        elif opcion == "5":

            menu_servicios_web()

        elif opcion == "6":

            ejecutar_hilos()

        elif opcion == "7":

            print("\nCerrando TechRepair System...")
            break

        else:

            print("\nOpcion incorrecta.")


def iniciar_sistema():

    acceso = Login()

    print("\n================================")
    print("       TECHREPAIR SYSTEM")
    print(" Sistema de Soporte Tecnico")
    print("================================")

    usuario = input("\nUsuario: ")
    contrasena = input("Contrasena: ")

    if acceso.autenticar(usuario, contrasena):

        print("\n¡ACCESO AUTORIZADO!")
        print("Bienvenido a TechRepair System.")

        mostrar_menu()

    else:

        print("\nACCESO DENEGADO")
        print("Usuario o contrasena incorrectos.")


if __name__ == "__main__":

    iniciar_sistema()
