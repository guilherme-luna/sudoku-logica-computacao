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
    if not isinstance(board, list) or len(board) != SIZE:
        raise ValueError("O tabuleiro deve ter exatamente 9 linhas.")

    for r, line in enumerate(board, start=1):
        if not isinstance(line, list) or len(line) != SIZE:
            raise ValueError(f"A linha {r} deve ter exatamente 9 valores.")
        for c, value in enumerate(line, start=1):
            # type() em vez de isinstance(): True/False não são aceitos.
            if type(value) is not int or not 0 <= value <= SIZE:
                raise ValueError(f"Valor inválido em ({r}, {c}): {value!r}")

    seen: set[tuple[str, int | tuple[int, int], int]] = set()
    for row, col in product(INDICES, INDICES):
        value = board[row][col]
        if value == 0:
            continue
        units = (
            ("linha", row, row + 1),
            ("coluna", col, col + 1),
            ("quadrante", (row // BOX, col // BOX), (row // BOX + 1, col // BOX + 1)),
        )
        for kind, key, label in units:
            if (kind, key, value) in seen:
                raise ValueError(f"Número {value} repetido: {kind} {label}.")
            seen.add((kind, key, value))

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
