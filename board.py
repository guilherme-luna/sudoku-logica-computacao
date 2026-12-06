from itertools import product

Board = list[list[int]]

BOX = 3
SIZE = BOX * BOX
VALUES = range(1, SIZE + 1)
INDICES = range(SIZE)
POSITIONS = range(1, BOX + 1)

SUDOKU_ENUNCIADO: Board = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9],
]

SUDOKU_IMPOSSIVEL: Board = [
    [1, 2, 3, 4, 5, 6, 7, 8, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 9],
] + [[0] * SIZE for _ in range(SIZE - 2)]

SUDOKU_VAZIO: Board = [[0] * SIZE for _ in range(SIZE)]

# "Sudoku mais difícil do mundo" (Arto Inkala, 2012): 21 pistas, solução única.
SUDOKU_DIFICIL: Board = [
    [8, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 3, 6, 0, 0, 0, 0, 0],
    [0, 7, 0, 0, 9, 0, 2, 0, 0],
    [0, 5, 0, 0, 0, 7, 0, 0, 0],
    [0, 0, 0, 0, 4, 5, 7, 0, 0],
    [0, 0, 0, 1, 0, 0, 0, 3, 0],
    [0, 0, 1, 0, 0, 0, 0, 6, 8],
    [0, 0, 8, 5, 0, 0, 0, 1, 0],
    [0, 9, 0, 0, 0, 0, 4, 0, 0],
]

TABULEIROS: dict[str, Board] = {
    "enunciado": SUDOKU_ENUNCIADO,
    "impossivel": SUDOKU_IMPOSSIVEL,
    "vazio": SUDOKU_VAZIO,
    "dificil": SUDOKU_DIFICIL,
}


def validate_board(board: Board) -> None:
    if len(board) != SIZE or any(len(line) != SIZE for line in board):
        raise ValueError("O tabuleiro deve ser 9x9.")

    seen = set()
    for row, col in product(INDICES, INDICES):
        value = board[row][col]
        # type() em vez de isinstance(): True/False não são aceitos.
        if type(value) is not int or not 0 <= value <= SIZE:
            raise ValueError(f"Valor inválido em ({row + 1}, {col + 1}): {value!r}")
        if value == 0:
            continue
        for unit in (("na linha", row), ("na coluna", col), ("no quadrante", row // BOX, col // BOX)):
            if (unit, value) in seen:
                raise ValueError(f"Número {value} repetido {unit[0]} da célula ({row + 1}, {col + 1}).")
            seen.add((unit, value))


def format_board(board: Board) -> str:
    separator = "+-------+-------+-------+"
    lines = [separator]
    for row in INDICES:
        blocks = (
            " ".join(str(v) if v else "." for v in board[row][start:start + BOX])
            for start in range(0, SIZE, BOX)
        )
        lines.append("| " + " | ".join(blocks) + " |")
        if (row + 1) % BOX == 0:
            lines.append(separator)
    return "\n".join(lines)
