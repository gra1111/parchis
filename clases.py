import pygame


class jugador:
    def __init__(self, nombre, color, lista_casillas):
        self.nombre = nombre
        self.tablero = tablero(nombre[0], lista_casillas)
        self.ficha_1 = ficha(
            self.nombre[0] + "1", self.tablero.head, color, self.tablero)
        self.ficha_2 = ficha(
            self.nombre[0] + "2", self.tablero.head, color, self.tablero)
        self.ficha_3 = ficha(
            self.nombre[0] + "3", self.tablero.head, color, self.tablero)
        self.ficha_4 = ficha(
            self.nombre[0] + "4", self.tablero.head, color, self.tablero)
        self.next = None
        self.lista_fichas = [self.ficha_1,
                             self.ficha_2, self.ficha_3, self.ficha_4]


class lista_jugadores:
    def __init__(self):
        self.head = None
        self.last = None

    def Anadir_jugador(self, jugador):
        if (self.head == None):
            self.head = jugador
            self.last = jugador
        else:
            self.last.next = jugador
            jugador.next = self.head
            self.head = jugador


class ficha:
    def __init__(self, nombre, casilla, color, Tablero):
        self.nombre = nombre
        self.casilla = casilla
        self.color = color
        self.tablero = Tablero

    def dibujar(self, pantalla, diccionario_posiciones):
        num_fichas = len(self.casilla.ocupantes)
        x, y = diccionario_posiciones[self.casilla.codigo]
        if num_fichas > 1 and self in self.casilla.ocupantes:
            indice_ficha = self.casilla.ocupantes.index(self)
            x = int(x)+10*indice_ficha
            y = int(y)+10*indice_ficha
        pygame.draw.circle(pantalla, (0, 0, 0),
                           (int(x), int(y)), 17)
        pygame.draw.circle(pantalla, self.color,
                           (int(x), int(y)), 15)
        fuente = pygame.font.Font(None, 24)
        text_surf = fuente.render(self.nombre, True, (0, 0, 0))
        text_rect = text_surf.get_rect(center=(int(x), int(y)))
        pantalla.blit(text_surf, text_rect)


class casilla:
    def __init__(self, codigo, protegida, anterior):
        self.codigo = codigo
        self.ant = anterior
        self.siguiente = None
        self.protegida = protegida
        self.ocupantes = []
        self.salida = None


class tablero:
    def __init__(self, color, lista_casillas):
        self.head = casilla(color + "0", True, None)
        Casilla = casilla(color+str(1), False, None)
        ini = Casilla
        for i in range(2, 9):
            aux = casilla(color+str(i), False, None)
            Casilla.siguiente = aux
            aux.ant = Casilla
            Casilla = aux
        if color == "a":
            n1 = 5
            n2 = 68
        elif color == "b":
            n1 = 22
            n2 = 17
        elif color == "g":
            n1 = 56
            n2 = 51
        elif color == "r":
            n1 = 39
            n2 = 34
        self.head.siguiente = lista_casillas[n1-1]
        self.last = lista_casillas[n2-1]
        lista_casillas[n2-1].salida = ini

    def __str__(self):
        string = ""
        ficha = self.head
        while ficha != self.last:
            string += ficha.codigo + "->"
            ficha = ficha.siguiente
        string += ficha.codigo+"->"
        ficha = ficha.salida
        while ficha.siguiente != None:
            string += ficha.codigo + "->"
            ficha = ficha.siguiente
        string += ficha.codigo
        return string
