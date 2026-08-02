import pygame
import funciones as f
from clases import *
if __name__ == "__main__":

    verde = (0, 255, 0)
    rojo = (255, 0, 0)
    amarillo = (255, 255, 0)
    azul = (0, 0, 255)
    diccionario = f.crear_dicc()
    print("Bienvenido al parchís")
    lista_jug, num = f.elegir_num_jugadores()
    turno = f.escoger_orden(lista_jug, num)
    pygame.init()
    pantalla = pygame.display.set_mode((900, 1000))
    pygame.display.set_caption("Parchis de Guille y Jorge")
    imagen = pygame.image.load('tablero_parchis.jpg')
    imagen = pygame.transform.scale(imagen, (900, 900))
    terminar = False
    fichas = list()
    jugador = lista_jug.head
    for i in range(num):
        fichas.append(jugador.ficha_1)
        fichas.append(jugador.ficha_2)
        fichas.append(jugador.ficha_3)
        fichas.append(jugador.ficha_4)
        jugador = jugador.next

    esperando_dado = True
    ficha_a_mover = None
    str = ""
    dibujado = False
    cerrar = False
    while not terminar:
        pantalla.blit(imagen, (0, 0))
        for Ficha in fichas:
            Ficha.dibujar(pantalla, diccionario)
        if esperando_dado and not dibujado:
            str += f"Turno de {turno.nombre}, presiona espacio para lanzar el dado"
            f.dibujar_texto(pantalla, str)
            dibujado = True

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                terminar = True
            if evento.type == pygame.KEYDOWN:
                if esperando_dado and evento.key == pygame.K_SPACE:
                    fichas_mover, dado = f.elegir_ficha_a_mover(turno)
                    if fichas_mover != []:
                        fichas_mover_nombres = []
                        esperando_dado = False
                        str = f"{turno.nombre} ha sacado un {dado}, puede mover las fichas: "
                        for Ficha in fichas_mover:
                            str += Ficha.nombre[1] + " "
                            fichas_mover_nombres.append(Ficha.nombre[1])
                        str += ". Presiona en el teclado el número de la ficha que quieres mover"
                        f.dibujar_texto(pantalla, str)
                    else:
                        str = f"{turno.nombre} ha sacado un {dado}, no puede mover ninguna ficha. "
                        turno = turno.next
                        esperando_dado = True
                        dibujado = False

                elif not esperando_dado and evento.unicode.isdigit():
                    tecla = evento.unicode
                    if tecla in fichas_mover_nombres:
                        indice = fichas_mover_nombres.index(tecla)
                        ficha_a_mover = fichas_mover[indice]
                        turno, terminar = f.jugar_partida(
                            turno, ficha_a_mover, dado)
                        esperando_dado = True
                        str = ""
                        dibujado = False
        # elif evento.type == pygame.MOUSEBUTTONDOWN:
                # fichero = open("posiciones.txt", "a")
                # x, y = evento.pos
                # fichero.write(f"r0:{x};{y}\n")
        # turno = f.jugar_partida(turno)
        pygame.display.flip()
    pygame.quit()
