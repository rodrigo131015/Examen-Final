# examen_final.py
# Examen final - Gestión de pacientes con Árbol Binario de Búsqueda, archivos de texto y Git

class NodoPaciente:
    def __init__(self, dni, nombre, prioridad):
        self.dni = dni              # int
        self.nombre = nombre        # str
        self.prioridad = prioridad  # int (1 = baja, 2 = media, 3 = alta, por ejemplo)
        self.izq = None
        self.der = None


def insertar_paciente(raiz, paciente):
    """Inserta un paciente en el ABB ordenado por dni.
    Esta función YA está implementada para el examen.
    No modificar.
    """
    if raiz is None:
        return paciente

    if paciente.dni < raiz.dni:
        raiz.izq = insertar_paciente(raiz.izq, paciente)
    elif paciente.dni > raiz.dni:
        raiz.der = insertar_paciente(raiz.der, paciente)
    # Si el dni es igual, no insertamos duplicado (se podría actualizar, pero no es el objetivo aquí).
    return raiz


def cargar_pacientes_desde_archivo(ruta_archivo):
    """Lee el archivo pacientes.txt y construye el ABB de pacientes.
    Formato de cada línea: dni;nombre;prioridad
    """
    raiz = None

    try:
        with open(ruta_archivo, "r", encoding="utf-8") as f:
            for linea in f:
                linea = linea.strip()
                if not linea:
                    continue

                partes = linea.split(";")
                if len(partes) != 3:
                    # Línea mal formada, se ignora
                    continue

                dni_str, nombre, prioridad_str = partes
                try:
                    dni = int(dni_str)
                    prioridad = int(prioridad_str)
                except ValueError:
                    # Datos inválidos, se ignora la línea
                    continue

                nuevo = NodoPaciente(dni, nombre, prioridad)
                raiz = insertar_paciente(raiz, nuevo)

    except FileNotFoundError:
        print(f"Archivo no encontrado: {ruta_archivo}")

    return raiz


# =======================
# FUNCIONES A COMPLETAR POR EL ESTUDIANTE
# =======================


def buscar_paciente(raiz, dni_busqueda):
    #Usamos la propiedad del ABB
    if raiz is None:
        return None

    if dni_busqueda < raiz.dni:
        return buscar_paciente(raiz.izq, dni_busqueda)
    elif dni_busqueda > raiz.dni:
        return buscar_paciente(raiz.der, dni_busqueda)
    else:
        return raiz


def mostrar_pacientes_inorden(raiz):
    #Usamos el tipo de recorrido "inorden", empezamos por la izquierda
    #continuamos con el nodo raiz y luego la derecha
    if raiz is not None:
        mostrar_pacientes_inorden(raiz.izq)
        print(f"{raiz.dni} - {raiz.nombre} - {raiz.prioridad}")
        mostrar_pacientes_inorden(raiz.der)


def generar_reporte_prioridad_alta(raiz, ruta_salida, prioridad_minima):
    #iniciamos un contador de los pacientes con prioridad minima
    total = 0

    def reco(raiz, archivo):
        nonlocal total
        if raiz is not None:
            #recorremos el subarbol izquierdo
            reco(raiz.izq, archivo)
            #Seleccionamos solo los pacientes mayores a la prioridad minima
            if raiz.prioridad >= prioridad_minima:
                archivo.write(f"{raiz.dni};{raiz.nombre};{raiz.prioridad}\n")
                #Contador de los pacientes que cumplen la condicion
                total += 1
            #Recorremos el subarbol derecho
            reco(raiz.der, archivo)
    #Abrimos el archivo en modo escritura
    with open(ruta_salida, "w", encoding="utf-8") as archivo:
        #LLamamos a la funcion recursiva
        reco(raiz, archivo)


def contar_pacientes_hoja(raiz):
    #Si la raiz esta vacia, retornamos 0
    if raiz is None:
        return 0
    #Si la raiz izquierda y la derecha estan vacias retornamos 1 (hoja)
    if raiz.izq is None and raiz.der is None:
        return 1
    #Si se tiene al menos un hijo, seguimos contando de forma recursiva
    # en el subárbol izquierdo y en el derecho

    return contar_pacientes_hoja(raiz.izq) + contar_pacientes_hoja(raiz.der)



# =======================
# MENÚ Y PROGRAMA PRINCIPAL
# =======================


def mostrar_menu():
    print("=== Menú - Gestión de pacientes ===")
    print("1. Mostrar contenido original de pacientes.txt")
    print("2. Listar pacientes ordenados por DNI (inorden)")
    print("3. Generar reporte de prioridad alta en archivo")
    print("4. Mostrar cantidad de pacientes hoja en el árbol")
    print("0. Salir")


def main():
    ruta_pacientes = "pacientes.txt"
    raiz = cargar_pacientes_desde_archivo(ruta_pacientes)

    if raiz is None:
        print("No se pudo cargar el árbol de pacientes.")
    else:
        print("Árbol de pacientes cargado desde pacientes.txt")

    while True:
        mostrar_menu()
        opcion = input("Elija una opción: ").strip()

        if opcion == "1":
            # Versión inicial del esqueleto:
            # Muestra todos los registros tal como están en el archivo pacientes.txt.
            # En el examen, el estudiante deberá MODIFICAR esta opción para que:
            # 1) Pida un DNI al usuario.
            # 2) Use buscar_paciente(raiz, dni) para mostrar solo ese paciente.
            try:
                #Ingresamos el DNI
                dni = int(input("Ingrese el DNI a buscar: "))
                #LLamamos a la funcion buscar paciente con el DNI ingresado
                paciente = buscar_paciente(raiz, dni)
                #Si el paciente se encuentra, imprimimos sus datos
                if paciente:
                    print("Paciente encontrado:")
                    print(f"{paciente.dni} - {paciente.nombre} - {paciente.prioridad}")
                else:
                    print("Paciente no encontrado.")
            # Si se ingresa un valor no numérico, se captura el error
            # y se muestra un mensaje indicando que el DNI es inválido
            except ValueError:
                print("DNI inválido.")

        elif opcion == "2":
             #LLamomos a la funcion mostrar pacientes inorden
             print("\nPacientes ordenados por DNI:")
             mostrar_pacientes_inorden(raiz)

        elif opcion == "3":
            try:
                #Ingresamos la prioridad minima
                prioridad_minima = int(input("Ingrese la prioridad mínima: "))
                #LLamamos a la funcion generar reporte prioridad alta
                generar_reporte_prioridad_alta(raiz, "reporte_prioridad_alta.txt", prioridad_minima)
                print("Reporte generado correctamente en 'reporte_prioridad_alta.txt'")
            except ValueError:
                # Si se ingresa algo que no es un número,capturamos el error 
                # y mostramos un mensaje indicando que la prioridad no es válida
                
                print("Prioridad inválida.")

        elif opcion == "4":
            #LLamamos a la funcion contar pacientes hoja
            hojas = contar_pacientes_hoja(raiz)
            print(f"Cantidad de pacientes hoja: {hojas}")

        elif opcion == "0":
            print("Saliendo del programa...")
            break

        else:
            print("Opción inválida, intente de nuevo.")


if __name__ == "__main__":
    main()
