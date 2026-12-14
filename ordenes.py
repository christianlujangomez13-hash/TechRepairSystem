from utilidades.base_datos import conectar


def registrar_orden():

    print("\n--- REGISTRAR ORDEN DE SERVICIO ---")

    descripcion = input("Descripcion del servicio: ")
    estado = input("Estado de la orden: ")
    equipo_id = input("ID del equipo: ")

    conexion = conectar()
    cursor = conexion.cursor()

    try:
        cursor.execute(
            "SELECT id FROM equipos WHERE id = ?",
            (equipo_id,)
        )

        if cursor.fetchone() is None:
            print("\nEl equipo indicado no existe.")
            return

        cursor.execute("""
            INSERT INTO ordenes (descripcion, estado, equipo_id)
            VALUES (?, ?, ?)
        """, (descripcion, estado, equipo_id))

        conexion.commit()
        print("\nOrden registrada correctamente.")

    finally:
        conexion.close()


def consultar_ordenes():

    print("\n--- LISTA DE ORDENES DE SERVICIO ---")

    conexion = conectar()
    cursor = conexion.cursor()

    try:
        cursor.execute("""
            SELECT id, descripcion, estado, equipo_id
            FROM ordenes
        """)

        ordenes = cursor.fetchall()

        if ordenes:
            for orden in ordenes:
                print("\nID:", orden[0])
                print("Descripcion:", orden[1])
                print("Estado:", orden[2])
                print("ID del equipo:", orden[3])
        else:
            print("No hay ordenes registradas.")

    finally:
        conexion.close()


def modificar_orden():

    consultar_ordenes()

    id_orden = input("\nID de la orden a modificar: ")

    conexion = conectar()
    cursor = conexion.cursor()

    try:
        cursor.execute(
            "SELECT * FROM ordenes WHERE id = ?",
            (id_orden,)
        )

        orden = cursor.fetchone()

        if orden:
            descripcion = input("Nueva descripcion: ")
            estado = input("Nuevo estado: ")
            equipo_id = input("Nuevo ID del equipo: ")

            cursor.execute(
                "SELECT id FROM equipos WHERE id = ?",
                (equipo_id,)
            )

            if cursor.fetchone() is None:
                print("\nEl equipo indicado no existe.")
                return

            cursor.execute("""
                UPDATE ordenes
                SET descripcion = ?, estado = ?, equipo_id = ?
                WHERE id = ?
            """, (descripcion, estado, equipo_id, id_orden))

            conexion.commit()
            print("\nOrden actualizada correctamente.")

        else:
            print("\nOrden no encontrada.")

    finally:
        conexion.close()


def eliminar_orden():

    consultar_ordenes()

    id_orden = input("\nID de la orden a eliminar: ")

    conexion = conectar()
    cursor = conexion.cursor()

    try:
        cursor.execute(
            "DELETE FROM ordenes WHERE id = ?",
            (id_orden,)
        )

        if cursor.rowcount > 0:
            conexion.commit()
            print("\nOrden eliminada correctamente.")
        else:
            print("\nOrden no encontrada.")

    finally:
        conexion.close()


def menu_ordenes():

    while True:

        print("\n==============================")
        print("   GESTION DE ORDENES")
        print("==============================")
        print("1. Registrar orden")
        print("2. Consultar ordenes")
        print("3. Modificar orden")
        print("4. Eliminar orden")
        print("5. Regresar al menu principal")

        opcion = input("\nSelecciona una opcion: ")

        if opcion == "1":
            registrar_orden()

        elif opcion == "2":
            consultar_ordenes()

        elif opcion == "3":
            modificar_orden()

        elif opcion == "4":
            eliminar_orden()

        elif opcion == "5":
            break

        else:
            print("\nOpcion incorrecta.")
