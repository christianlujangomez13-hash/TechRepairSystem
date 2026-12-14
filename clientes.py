from utilidades.base_datos import conectar


def registrar_cliente():

    print("\n--- REGISTRAR CLIENTE ---")

    nombre = input("Nombre: ")
    telefono = input("Telefono: ")
    correo = input("Correo: ")

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        INSERT INTO clientes (nombre, telefono, correo)
        VALUES (?, ?, ?)
    """, (nombre, telefono, correo))

    conexion.commit()
    conexion.close()

    print("\nCliente registrado correctamente.")


def consultar_clientes():

    print("\n--- LISTA DE CLIENTES ---")

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM clientes")
    clientes = cursor.fetchall()

    if clientes:
        for cliente in clientes:
            print("\nID:", cliente[0])
            print("Nombre:", cliente[1])
            print("Telefono:", cliente[2])
            print("Correo:", cliente[3])
    else:
        print("No hay clientes registrados.")

    conexion.close()


def modificar_cliente():

    consultar_clientes()

    id_cliente = input("\nID del cliente a modificar: ")

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute(
        "SELECT * FROM clientes WHERE id = ?",
        (id_cliente,)
    )

    cliente = cursor.fetchone()

    if cliente:
        nombre = input("Nuevo nombre: ")
        telefono = input("Nuevo telefono: ")
        correo = input("Nuevo correo: ")

        cursor.execute("""
            UPDATE clientes
            SET nombre = ?, telefono = ?, correo = ?
            WHERE id = ?
        """, (nombre, telefono, correo, id_cliente))

        conexion.commit()
        print("\nCliente actualizado correctamente.")

    else:
        print("\nCliente no encontrado.")

    conexion.close()


def eliminar_cliente():

    consultar_clientes()

    id_cliente = input("\nID del cliente a eliminar: ")

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute(
        "DELETE FROM clientes WHERE id = ?",
        (id_cliente,)
    )

    if cursor.rowcount > 0:
        print("\nCliente eliminado correctamente.")
    else:
        print("\nCliente no encontrado.")

    conexion.commit()
    conexion.close()


def menu_clientes():

    while True:

        print("\n==============================")
        print("       GESTION DE CLIENTES")
        print("==============================")
        print("1. Registrar cliente")
        print("2. Consultar clientes")
        print("3. Modificar cliente")
        print("4. Eliminar cliente")
        print("5. Regresar al menu principal")

        opcion = input("\nSelecciona una opcion: ")

        if opcion == "1":
            registrar_cliente()

        elif opcion == "2":
            consultar_clientes()

        elif opcion == "3":
            modificar_cliente()

        elif opcion == "4":
            eliminar_cliente()

        elif opcion == "5":
            break

        else:
            print("Opcion incorrecta.")
