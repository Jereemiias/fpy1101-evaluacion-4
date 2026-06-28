# Funciones del Menu

def mostrar_menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Agregar libro")
    print("2. Buscar libro")
    print("3. Eliminar libro")
    print("4. Actualizar disponibilidad")
    print("5. Mostrar libros")
    print("6. Salir")
    print("====================================")


def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese una opción: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Error: opción invalida.")
        except ValueError:
            print("Error: debe ingresar un número.")


# Funciones de Validación

def validar_titulo(titulo):
    return titulo.strip() != ""


def validar_copias(copias):
    return copias >= 0


def validar_prestamo(prestamo):
    return prestamo > 0


# Funciones de Operación

def agregar_libro(libros):
    print("\n===== AGREGAR LIBRO =====")

    titulo = input("Título: ")

    if not validar_titulo(titulo):
        print("Error: título invalido.")
        return

    try:
        copias = int(input("Copias: "))
    except ValueError:
        print("Error: las copias deben ser numericas.")
        return

    if not validar_copias(copias):
        print("Error: copias invalidas.")
        return

    try:
        prestamo = int(input("Días de prestamo: "))
    except ValueError:
        print("Error: prestamo invalido.")
        return

    if not validar_prestamo(prestamo):
        print("Error: prestamo invalido.")
        return

    libro = {
        "titulo": titulo,
        "copias": copias,
        "prestamo": prestamo,
        "disponible": False
    }

    libros.append(libro)
    print("Libro agregado correctamente.")


def buscar_libro(libros, titulo):
    for i in range(len(libros)):
        if libros[i]["titulo"] == titulo:
            return i
    return -1


def eliminar_libro(libros):
    print("===== ELIMINAR LIBRO =====")

    titulo = input("Título a eliminar: ")
    posicion = buscar_libro(libros, titulo)

    if posicion != -1:
        libros.pop(posicion)
        print("Libro eliminado.")
    else:
        print(f"El libro '{titulo}' no se encuentra registrado.")


def actualizar_disponibilidad(libros):
    for libro in libros:
        if libro["copias"] >= 1:
            libro["disponible"] = True
        else:
            libro["disponible"] = False

    print("Disponibilidad actualizada.")


def mostrar_libros(libros):
    print("===== MOSTRAR LIBROS =====")

    actualizar_disponibilidad(libros)

    if len(libros) == 0:
        print("No hay libros registrados.")
        return

    print("=== LISTA DE LIBROS ===")

    for libro in libros:
        print("Titulo:", libro["titulo"])
        print("Copias:", libro["copias"])
        print("Préstamo:", libro["prestamo"])

        if libro["disponible"]:
            print("Estado: DISPONIBLE")
        else:
            print("Estado: SIN COPIAS")

        print("****************************************")


# Programa Principal

def main():
    libros = []
    opcion = 0

    while opcion != 6:
        mostrar_menu()
        opcion = leer_opcion()

        if opcion == 1:
            agregar_libro(libros)

        elif opcion == 2:
            print("\n===== BUSCAR LIBRO =====")
            titulo = input("Título a buscar: ")
            posicion = buscar_libro(libros, titulo)

            if posicion != -1:
                libro = libros[posicion]

                print("Libro encontrado en posición:", posicion)
                print("Título:", libro["titulo"])
                print("Copias:", libro["copias"])
                print("Préstamo:", libro["prestamo"])
                if libro["disponible"]:
                    print("Estado: DISPONIBLE")
                else:
                    print("Estado: SIN COPIAS")
            else:
                print("Libro no encontrado.")

        elif opcion == 3:
            eliminar_libro(libros)

        elif opcion == 4:
            actualizar_disponibilidad(libros)

        elif opcion == 5:
            mostrar_libros(libros)

        elif opcion == 6:
            print("Gracias por usar el sistema. Vuelva Pronto.")


main()