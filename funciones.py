import random
import pygame
from clases import *


def tirar_dado() -> int:
    num = random.randint(1, 6)
    return num


def crear_casillas():
    protegidas = [5, 12, 17, 22, 29, 34, 39, 46, 51, 56, 63, 68]
    casillas_lista = list()
    for i in range(1, 69):
        if i in protegidas:
            especial = True
        else:
            especial = False
        Casilla = casilla(str(i), especial, None)
        casillas_lista.append(Casilla)

    ini = casillas_lista[0]
    aux = ini
    for i in range(1, 68):
        Casilla = casillas_lista[i]
        aux.siguiente = Casilla
        Casilla.ant = aux
        aux = Casilla
    aux.siguiente = ini
    return casillas_lista


def elegir_num_jugadores():
    lista_casillas = crear_casillas()
    verde = (0, 255, 0)
    rojo = (255, 0, 0)
    amarillo = (255, 255, 0)
    azul = (0, 0, 255)
    lista_colores = ["amarillo", "blue", "rojo", "green"]
    lista_colores_coords = [amarillo, azul, rojo, verde]
    num = int(input("Escoge el numero de jugadores (2-4): "))
    while 1 >= num or 5 <= num:
        print("El número no es válido, inténtalo otra vez")
        num = int(input("Escoge el numero de jugadores (2-4): "))

    lista = lista_jugadores()
    for i in range(num):
        persona = jugador(
            lista_colores[i], lista_colores_coords[i], lista_casillas)
        lista.Anadir_jugador(persona)

    return lista, num


def escoger_orden(lista_jugadores: object, num: int) -> object:
    max = 0
    jugador = lista_jugadores.head
    for i in range(num):
        dado = tirar_dado()
        if dado > max:
            max = dado
            jugador_max = jugador
        print(f"El jugador: {jugador.nombre} ha obtenido un {dado}")
        jugador = jugador.next
    print(
        f"Por tanto comenzara el jugador {jugador_max.nombre}, siendo el siguiente el jugador {jugador_max.next.nombre}")

    return jugador_max


def jugar_partida(turno: object, ficha, dado):
    if type(ficha) != str:
        terminar = mover_ficha(ficha, dado, turno)
        if dado != 6 and not terminar:
            turno = turno.next
    else:
        print("Por tanto turno del siguiente jugador")
        turno = turno.next

    return turno, terminar


def elegir_ficha_a_mover(turno):
    dado = tirar_dado()
    fichas_mover = []
    if dado == 5:
        for ficha in turno.lista_fichas:
            barrera = mirar_barrera(dado, ficha)
            if not barrera:
                fichas_mover.append(ficha)

    else:
        for ficha in turno.lista_fichas:
            barrera = mirar_barrera(dado, ficha)
            if ficha.casilla.codigo != turno.nombre[0]+"0" and not barrera:
                fichas_mover.append(ficha)
    return fichas_mover, dado


def crear_dicc():
    diccionario = dict()
    fichero = open("posiciones.txt", "r")
    for i in fichero:
        linea = i.rstrip()
        clave, lista = linea.split(":")
        lista = lista.split(";")
        diccionario[clave] = lista
    return diccionario


def dibujar_texto(pantalla, texto):
    pygame.draw.rect(pantalla, (0, 0, 0), [0, 900, 900, 1000], 0)
    blanco = (250, 250, 250)
    fuente = pygame.font.SysFont("arial", 20)
    texto = fuente.render(texto, True, blanco)
    pantalla.blit(texto, (10, 925))


def mover_ficha(ficha: object, dado: int, jugador: object) -> bool:
    casilla = ficha.casilla
    casilla_in = casilla
    casilla = avanzar(ficha, dado)
    ficha.casilla = casilla
    comido = comprobar_comido(ficha, casilla)
    while comido:
        if casilla_in.codigo != "g0" and casilla_in.codigo != "r0" and casilla_in.codigo != "a0" and casilla_in.codigo != "b0" and ficha in casilla_in.ocupantes:
            indice = casilla_in.ocupantes.index(ficha)
            casilla_in.ocupantes = casilla_in.ocupantes[0:indice] + \
                casilla_in.ocupantes[indice + 1:]

        barrera = mirar_barrera(20, ficha)
        if not barrera:
            casilla = avanzar(ficha, 20)
        comido = comprobar_comido(ficha, casilla)
        casilla_in = casilla

    casilla.ocupantes.append(ficha)
    ficha.casilla = casilla
    if casilla.codigo == "g8" or casilla.codigo == "b8" or casilla.codigo == "a8" or casilla.codigo == "r8":
        print(f"Enhorabuena la ficha {ficha.nombre} == ha llegado a su casa")
    if casilla_in.codigo != "g0" and casilla_in.codigo != "r0" and casilla_in.codigo != "a0" and casilla_in.codigo != "b0" and ficha in casilla_in.ocupantes:
        indice = casilla_in.ocupantes.index(ficha)
        casilla_in.ocupantes = casilla_in.ocupantes[0:indice] + \
            casilla_in.ocupantes[indice + 1:]
    if len(casilla.ocupantes) == 4:
        terminar = True
    else:
        terminar = False
    return terminar


def avanzar(ficha, dado):
    tablero = ficha.tablero
    casilla = ficha.casilla
    i = 0
    if casilla.codigo == "g0" or casilla.codigo == "b0" or casilla.codigo == "a0" or casilla.codigo == "r0":
        casilla = casilla.siguiente
    else:
        while i < dado:
            if casilla.codigo == "g8" or casilla.codigo == "b8" or casilla.codigo == "a8" or casilla.codigo == "r8":
                while i < dado:
                    casilla = casilla.ant
                    i += 1
            else:
                if casilla.salida != None:
                    if tablero.last == casilla:
                        casilla = casilla.salida
                    else:
                        casilla = casilla.siguiente
                else:

                    casilla = casilla.siguiente
                    i += 1
    return casilla


def comprobar_comido(ficha, casilla):
    if len(casilla.ocupantes) == 0 or casilla.protegida == True:
        comido = False
    else:
        ficha_comida = casilla.ocupantes[0]
        if ficha_comida.color == ficha.color:
            comido = False
        else:
            print(
                f"{ficha.nombre} Has comido la ficha: {ficha_comida.nombre}, que volverá al inicio. Por tanto avanzas 10 posiciones")
            comido = True
            ficha_comida.casilla = ficha_comida.tablero.head
            casilla.ocupantes = []

    return comido


def mirar_barrera(dado, ficha):
    tablero = ficha.tablero
    casilla = ficha.casilla
    final = ["g8", "b8", "a8", "r8"]
    inicio = ["g0", "b0", "a0", "r0"]
    if casilla.codigo in inicio:
        if len(casilla.siguiente.ocupantes) < 2:
            return False
        else:
            return True
    else:
        for i in range(dado):
            if casilla.codigo in final:
                return True
            elif casilla.siguiente.codigo in final:
                return False
            else:
                if len(casilla.siguiente.ocupantes) < 2:
                    if casilla.salida != None:
                        if tablero.last == casilla:
                            casilla = casilla.salida
                        else:
                            casilla = casilla.siguiente
                    else:

                        casilla = casilla.siguiente
                else:
                    return True
    return False
