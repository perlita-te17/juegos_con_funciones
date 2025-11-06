#--- Asistente del Juego Basta (versión funcional mejorada y documentada)---
from random import choice 
from time import sleep 
from os import system

# Diccionario global para almacenar las palabras capturadas en cada ronda
palabras = {}


# =============================================================
# FUNCIONES DEL MODELO (LÓGICA DEL JUEGO)
# =============================================================

def obtenerLetra(letras="abcdefghijklmnopqrstuvwxyz"):
    """
    Selecciona una letra al azar del conjunto disponible y la elimina del listado.

    Args:
        letras (str): Cadena de letras disponibles para jugar.

    Returns:
        tuple: (letra, letras_actualizadas)
            - letra (str): Letra elegida al azar.
            - letras_actualizadas (str): Cadena original sin la letra seleccionada.
    """
    letra = choice(letras)             # Selecciona una letra al azar
    letras = letras.replace(letra, "") # La quita de la lista disponible
    return letra, letras


def configurarCategorias(**kwargs):
    """
    Crea un diccionario numerado de categorías a partir de argumentos nombrados (**kwargs).

    Args:
        **kwargs: Pares clave=valor representando categorías personalizadas.

    Returns:
        dict: Diccionario con índices numéricos y nombres de categorías.
    """
    categorias = {}
    for indice, (llave, valor) in enumerate(kwargs.items(), start=1): #Enumerate regresa la cantidad de items en el diccionario y las tuplas de llave+valor
        categorias[indice] = valor.capitalize()  # Capitaliza el nombre de cada categoría
    return categorias


def imprimirCategorias(categorias):
    """
    Muestra en consola el menú de categorías numeradas.

    Args:
        categorias (dict): Diccionario con las categorías del juego.
    """
    for llave, valor in categorias.items():
        print(f"{llave}. {valor}")


def capturarPalabras(categorias, categoria, palabra):
    """
    Guarda una palabra en el diccionario global `palabras`, asociándola a su categoría.

    Args:
        categorias (dict): Diccionario de categorías numeradas.
        categoria (int): Número de categoría seleccionada.
        palabra (str): Palabra ingresada por el jugador.

    Returns:
        dict: Diccionario actualizado con las palabras capturadas.
    """
    global palabras
    palabras[categorias[categoria]] = palabra
    return palabras


def imprimirResumen(categorias, palabras):
    """
    Muestra todas las palabras registradas (o indica si no se ingresó ninguna).

    Args:
        categorias (dict): Diccionario de categorías.
        palabras (dict): Diccionario con las palabras capturadas.
    """
    print("\n--- RESUMEN DE PALABRAS ---")
    for categoria in categorias.values():
        if categoria in palabras:
            print(f"{categoria}: {palabras[categoria].capitalize()}")
        else:
            print(f"{categoria}: (sin palabra)")  # Caso en que no se escribió nada
    print("-----------------------------")


def asignarPuntos(categorias, palabras, puntos):
    """
    Calcula el total de puntos obtenidos en la ronda actual.

    Args:
        categorias (dict): Diccionario de categorías.
        palabras (dict): Palabras capturadas por el jugador.
        puntos (dict): Puntos asignados por cada categoría.

    Returns:
        int: Suma total de puntos de la ronda.
    """
    puntos_ronda = 0
    for categoria in categorias.values():
        valor = puntos.get(categoria, 0)#get() regresa el valor de puntos en esa categoría y por defalut regresa 0. 
        # Verifica tipo y convierte a entero si es posible
        if isinstance(valor, int): #isinstance, regresa un True, en caso de que valor sea entero. 
            puntos_ronda += valor
        elif isinstance(valor, str) and valor.isdigit(): #Entran desde un input, por tanto hay que controlar si son strings también y a su vez si es dígito para poder convertir a int. 
            puntos_ronda += int(valor)
    return puntos_ronda


def jugarRonda(categorias, letras, contadorRonda):
    """
    Controla el desarrollo de una ronda completa:
      - Selecciona una letra al azar.
      - Permite llenar categorías a elección del jugador.
      - Solicita puntos para las categorías llenadas.
      - Devuelve los resultados para la siguiente iteración.

    Args:
        categorias (dict): Categorías activas del juego.
        letras (str): Letras disponibles para elegir.
        contadorRonda (int): Número de ronda actual.

    Returns:
        tuple: (puntos_ronda, letras_restantes, nueva_ronda)
    """
    letra, letras = obtenerLetra(letras)  # Selecciona una letra aleatoria
    contadorRonda += 1

    print(f"\n--- Ronda {contadorRonda} ---")
    print(f"Letra seleccionada: {letra.upper()}")
    print("Categorías disponibles:")
    imprimirCategorias(categorias)

    global palabras #Hacemos referencia a la variable global de este código.
    palabras = {} #Vacíamos la variable para cada ronda.

    # Menú de selección dinámica:
    # El jugador decide qué categorías llenar (no todas son obligatorias).
    while True:
        seleccion = input("\nSelecciona una categoría (0 para terminar ronda): ")

        # Validación de entrada
        if not seleccion.isdigit():
            print("Por favor ingresa un número de categoría o 0 para salir.")
            continue

        seleccion = int(seleccion)
        if seleccion == 0:
            # Opción para salir del ciclo (terminar la ronda)
            break
        if seleccion not in categorias:
            print("Categoría no válida.")
            continue

        # Pide la palabra según la letra actual
        palabra = input(f"{categorias[seleccion]} con la letra {letra.upper()}: ").strip()
        if palabra == "":
            print("No ingresaste palabra. Puedes intentar otra categoría.")
            continue

        # Guarda la palabra
        capturarPalabras(categorias, seleccion, palabra)

    # Muestra todas las palabras capturadas en la ronda
    imprimirResumen(categorias, palabras)

    # Pide al jugador los puntos obtenidos en las categorías llenadas
    puntos = {}
    print("\n--- Asigna los puntos por categoría ---")
    for categoria in palabras.keys():
        puntos_categoria = input(f"Puntos para {categoria}: ")
        puntos[categoria] = puntos_categoria

    # Calcula total de puntos de la ronda
    puntos_ronda = asignarPuntos(categorias, palabras, puntos)
    print(f"\nPuntos de la ronda {contadorRonda}: {puntos_ronda}\n")

    # Pausa y limpia la pantalla para la siguiente ronda
    sleep(4)
    system("clear")

    return puntos_ronda, letras, contadorRonda


# =============================================================
# FUNCIÓN PRINCIPAL (CONTROL DEL JUEGO)
# =============================================================

def juegoBasta():
    """
    Función principal que gestiona el flujo completo del juego.

    - Configura categorías personalizadas.
    - Controla las rondas.
    - Calcula la puntuación total.
    """
    letras = "abcdefghijklmnopqrstuvwxyz"
    puntos_totales = 0
    contadorRonda = 0

    print("\n--- ¡Bienvenido al Asistente del Juego Basta! ---")
    print("Primero, configura tus categorías personalizadas.\n")
    
    # === CONFIGURACIÓN INTERACTIVA ===
    categorias_usuario = {}
    contador = 1

    #Permite al usuario definir sus propias categorías
    while True:
        categoria = input(f"Ingrese la categoría {contador} (deja vacío para terminar): ").strip()
        if categoria == "":
            break
        categorias_usuario[f"cat{contador}"] = categoria
        contador += 1

    #Si no se ingresan categorías, se cargan valores por defecto
    if not categorias_usuario:
        print("No ingresaste categorías. Se cargarán las categorías por defecto.")
        categorias_usuario = {
            "cat1": "Nombre",
            "cat2": "Apellido",
            "cat3": "Ciudad",
            "cat4": "Flor/Fruto",
            "cat5": "Animal"
        }

    #Genera el diccionario final con índices numéricos
    categorias = configurarCategorias(**categorias_usuario) #Se desempaqueta el diccionario usando **, para enviarlo solo como un compendio de pares en formato llave:valor.

    print("\nCategorías configuradas:")
    imprimirCategorias(categorias)
    sleep(2)
    system("clear")

    # === CICLO PRINCIPAL DEL JUEGO ===
    while True:
        # Ejecuta una ronda y obtiene los resultados
        puntos_ronda, letras, contadorRonda = jugarRonda(categorias, letras, contadorRonda)
        puntos_totales += puntos_ronda

        # Pregunta si el jugador quiere continuar
        continuar = input("¿Quieres seguir jugando? (s/n): ").lower()
        if continuar != "s" or letras == "":
            break

    # === RESULTADOS FINALES ===
    print(f"\nPUNTUACIÓN FINAL: {puntos_totales}")
    print("¡Gracias por jugar!")


# =============================================================
# EJECUCIÓN DIRECTA DEL PROGRAMA
# =============================================================
juegoBasta()