# Parchís (Parcheesi)

A playable version of the classic Spanish board game Parchís, written in Python with pygame.

This was a **first-year university project** for the Algorithms and Data Structures course of the Bachelor's Degree in IMAT at ICAI (Universidad Pontificia Comillas). It was one of my first programming projects, and the goal was to put into practice the fundamentals of the course: object-oriented programming and, above all, linked data structures. It was developed together with a classmate.

## What it demonstrates

The focus of the project is on the data structures behind the game rather than on graphics:

- The turn order of the players is modelled as a **circular linked list**, so that after the last player the turn goes back to the first one.
- Each player's path around the board is built as a **linked list of cells** (`casilla`), where every cell keeps references to the next and previous cell, and a separate link into the player's final "home" stretch.
- The game state (players, tokens, cells) is organized with **classes** (`jugador`, `ficha`, `casilla`, `tablero`, `lista_jugadores`).

The board itself is drawn from an image, and a text file maps each board position to its pixel coordinates so the tokens can be placed correctly.

## Requirements

- Python 3.10 or higher
- pygame

Install the dependency with:

```bash
pip install -r requirements.txt
```

## How to run

```bash
python main.py
```

The game starts in the terminal, where it asks for the number of players and sets up the turn order. After that, a pygame window opens with the board.

## Controls

The game is turn-based and controlled from the keyboard:

- Press `Space` to roll the dice on your turn.
- If you can move, the tokens you are allowed to move are listed on screen. Press the number key of the token you want to move.
- If no move is possible, the turn passes automatically to the next player.
- Close the window to quit.

## Project structure

```
.
├── main.py              # Entry point and main game loop
├── clases.py            # Classes and data structures (players, tokens, cells, board)
├── funciones.py         # Game logic (dice, turns, moves, setup)
├── posiciones.txt       # Board positions mapped to pixel coordinates
├── tablero_parchis.jpg  # Board image
└── requirements.txt
```

## Note

Both `posiciones.txt` and `tablero_parchis.jpg` are needed at runtime: the image is the board that is drawn, and the text file tells the program where each cell is located on that image.

## Authors

A first-year group project by Guillermo Ruiz de Azúa and a classmate, Bachelor's Degree in IMAT, ICAI (Universidad Pontificia Comillas).
