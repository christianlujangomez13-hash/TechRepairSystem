from utilidades.base_datos import conectar


def registrar_equipo():

    print("\n--- REGISTRAR EQUIPO ---")

    tipo = input("Tipo de equipo: ")
    marca = input("Marca: ")
    modelo = input("Modelo: ")
    cliente_id = input("ID del cliente (Enter si no tiene): ")

    if cliente_id == "":
        cliente_id = None

    conexion = conectar()
    cursor = conexion.cursor()

    try:
        if cliente_id is not None:
            cursor.execute(
                "SELECT id FROM clientes WHERE id = ?",
                (cliente_id,)
            )

            if cursor.fetchone() is None:
                print("\nEl cliente indicado no existe.")
                return

        cursor.execute("""
            INSERT INTO equipos (tipo, marca, modelo, cliente_id)
            VALUES (?, ?, ?, ?)
        """, (tipo, marca, modelo, cliente_id))

        conexion.commit()
        print("\nEquipo registrado correctamente.")

    finally:
        conexion.close()


def consultar_equipos():

    print("\n--- LISTA DE EQUIPOS ---")

    conexion = conectar()
    cursor = conexion.cursor()

    try:
        cursor.execute("""
            SELECT id, tipo, marca, modelo, cliente_id
            FROM equipos
        """)

        equipos = cursor.fetchall()

        if equipos:
            for equipo in equipos:
                print("\nID:", equipo[0])
                print("Tipo:", equipo[1])
                print("Marca:", equipo[2])
                print("Modelo:", equipo[3])
                print("ID del cliente:", equipo[4])
        else:
            print("No hay equipos registrados.")

    finally:
        conexion.close()


def modificar_equipo():

    consultar_equipos()

    id_equipo = input("\nID del equipo a modificar: ")

    conexion = conectar()
    cursor = conexion.cursor()

    try:
        cursor.execute(
            "SELECT * FROM equipos WHERE id = ?",
            (id_equipo,)
        )

        equipo = cursor.fetchone()

        if equipo:
            tipo = input("Nuevo tipo: ")
            marca = input("Nueva marca: ")
            modelo = input("Nuevo modelo: ")
            cliente_id = input(
                "Nuevo ID del cliente (Enter si no tiene): "
            )

            if cliente_id == "":
                cliente_id = None

            if cliente_id is not None:
                cursor.execute(
                    "SELECT id FROM clientes WHERE id = ?",
                    (cliente_id,)
                )

                if cursor.fetchone() is None:
                    print("\nEl cliente indicado no existe.")
                    return

            cursor.execute("""
                UPDATE equipos
                SET tipo = ?, marca = ?, modelo = ?, cliente_id = ?
                WHERE id = ?
            """, (tipo, marca, modelo, cliente_id, id_equipo))

            conexion.commit()
            print("\nEquipo actualizado correctamente.")

        else:
            print("\nEquipo no encontrado.")

    finally:
        conexion.close()


def eliminar_equipo():

    consultar_equipos()

    id_equipo = input("\nID del equipo a eliminar: ")

    conexion = conectar()
    cursor = conexion.cursor()

    try:
        cursor.execute(
            "DELETE FROM equipos WHERE id = ?",
            (id_equipo,)
        )

        if cursor.rowcount > 0:
            conexion.commit()
            print("\nEquipo eliminado correctamente.")
        else:
            print("\nEquipo no encontrado.")

    except Exception:
        print("\nNo se puede eliminar: el equipo tiene ordenes asociadas.")

    finally:
        conexion.close()


def menu_equipos():

    while True:

        print("\n==============================")
        print("       GESTION DE EQUIPOS")
        print("==============================")
        print("1. Registrar equipo")
        print("2. Consultar equipos")
        print("3. Modificar equipo")
        print("4. Eliminar equipo")
        print("5. Regresar al menu principal")

        opcion = input("\nSelecciona una opcion: ")

        if opcion == "1":
            registrar_equipo()

        elif opcion == "2":
            consultar_equipos()

        elif opcion == "3":
            modificar_equipo()

        elif opcion == "4":
            eliminar_equipo()

        elif opcion == "5":
            break

        else:
            print("\nOpcion incorrecta.")
