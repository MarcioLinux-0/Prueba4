

def mostrar_menu():
    print("----MENU PRINCIPAL----")
    print("1. Agregar atleta")
    print("2. Buscar atleta")
    print("3. Eliminar atleta")
    print("4. Actualizar estado")
    print("5. Mostrar atletas")
    print("6. Salir")
    print("-------------------------------")


def leer_opcion():
    while True:
        try:
            opcion = int(input("Elige una opcion (1-6): "))
        except ValueError:
            print("Ingresa un numero (1-6): ")
            continue

        if 1 <= opcion <= 6:
            return opcion
        print("La opcion debe estar entre el 1 y el 6.")


def validar_nombre(texto):
    return texto.strip() != ""


def validar_edad(texto):
    try:
        return int(texto) > 0
    except ValueError:
        return False


def validar_rendimiento(texto):
    try:
        valor = float(texto)
        return 0.0 <= valor <= 10.0
    except ValueError:
        return False


def agregar_atleta(atletas):
    nombre = input("Nombre: ")
    edad = input("Edad: ")
    rendimiento = input("Rendimiento (0.0 - 10.0): ")

    if not validar_nombre(nombre):
        print("el nombre no puede estar vacio")
        return
    if not validar_edad(edad):
        print("la edad debe ser mayor a 0")
        return
    if not validar_rendimiento(rendimiento):
        print("el rendimiento debe ser un numero decimal (0.0 - 10.0)")
        return

    atleta = {
        "nombre": nombre,
        "edad": int(edad),
        "rendimiento": float(rendimiento),
        "activo": False
    }
    atletas.append(atleta)
    print(f"Se agrego el atleta '{nombre}'.")


def buscar_atleta(atletas, nombre):
    for posicion, atleta in enumerate(atletas):
        if atleta["nombre"] == nombre:
            return posicion
    return -1


def eliminar_atleta(atletas, nombre):
    posicion = buscar_atleta(atletas, nombre)
    if posicion == -1:
        print(f"El atleta {nombre} no se encuentra registrado.")
    else:
        atletas.pop(posicion)
        print(f"Se eliminó el atleta {nombre}.")


def actualizar_estado(atletas):
    for atleta in atletas:
        atleta["activo"] = atleta["rendimiento"] >= 7.5


def mostrar_datos(atleta):
    estado = "Activo" if atleta["activo"] else "Inactivo"
    print(f"Nombre: {atleta['nombre']}")
    print(f"Edad: {atleta['edad']}")
    print(f"Rendimiento: {atleta['rendimiento']}")
    print(f"Estado: {estado}")
    


def mostrar_atletas(atletas):
    actualizar_estado(atletas)
    print("Lista de Atletas")
    if not atletas:
        print("No hay atletas registrados.")
    for atleta in atletas:
        mostrar_datos(atleta)


def main():
    atletas = []

    while True:
        mostrar_menu()
        opcion = leer_opcion()

        if opcion == 1:
            agregar_atleta(atletas)
        elif opcion == 2:
            nombre = input("Nombre a buscar: ")
            posicion = buscar_atleta(atletas, nombre)
            if posicion == -1:
                print(f"El atleta {nombre} no se encuentra registrado.")
            else:
                print(f"Posición encontrada (indice): {posicion}")
                mostrar_datos(atletas[posicion])
        elif opcion == 3:
            nombre = input("Nombre a eliminar: ")
            eliminar_atleta(atletas, nombre)
        elif opcion == 4:
            actualizar_estado(atletas)
            print("Estados actualizados.")
        elif opcion == 5:
            mostrar_atletas(atletas)
        elif opcion == 6:
            print("Gracias por usar el sistema. Vuelva Pronto")
            break


main()