from itertools import combinations, product

from board import BOX, INDICES, POSITIONS, VALUES, Board

Clause = list[int]
CNF = list[Clause]


def global_to_local(row: int, col: int) -> tuple[int, int, int, int]:
    quadrant_i, matrix_i = divmod(row, BOX)
    quadrant_j, matrix_j = divmod(col, BOX)
    return quadrant_i + 1, quadrant_j + 1, matrix_i + 1, matrix_j + 1


def local_to_global(
    quadrant_i: int, quadrant_j: int, matrix_i: int, matrix_j: int
) -> tuple[int, int]:
    row = (quadrant_i - 1) * BOX + (matrix_i - 1)
    col = (quadrant_j - 1) * BOX + (matrix_j - 1)
    return row, col


def proposition(
    value: int, matrix_i: int, matrix_j: int, quadrant_i: int, quadrant_j: int
) -> str:
    return f"{value}_{matrix_i}_{matrix_j}_{quadrant_i}_{quadrant_j}"


def build_mappings() -> tuple[dict[str, int], dict[int, str]]:
    names = (
        proposition(value, mi, mj, qi, qj)
        for qi, qj, mi, mj, value in product(
            POSITIONS, POSITIONS, POSITIONS, POSITIONS, VALUES
        )
    )
    to_int = {name: number for number, name in enumerate(names, start=1)}
    from_int = {number: name for name, number in to_int.items()}
    return to_int, from_int


mapping_to_int, mapping_from_int = build_mappings()


def literal(value: int, row: int, col: int) -> int:
    qi, qj, mi, mj = global_to_local(row, col)
    return mapping_to_int[proposition(value, mi, mj, qi, qj)]


def at_least_one(literals: list[int]) -> CNF:
    return [list(literals)]


def at_most_one(literals: list[int]) -> CNF:
    return [[-a, -b] for a, b in combinations(literals, 2)]


def exactly_one(literals: list[int]) -> CNF:
    return at_least_one(literals) + at_most_one(literals)


def cell_constraints() -> CNF:
    return [
        clause
        for row, col in product(INDICES, INDICES)
        for clause in exactly_one([literal(v, row, col) for v in VALUES])
    ]


def row_constraints() -> CNF:
    return [
        clause
        for row, value in product(INDICES, VALUES)
        for clause in exactly_one([literal(value, row, col) for col in INDICES])
    ]


def column_constraints() -> CNF:
    return [
        clause
        for col, value in product(INDICES, VALUES)
        for clause in exactly_one([literal(value, row, col) for row in INDICES])
    ]


def quadrant_constraints() -> CNF:
    formula: CNF = []
    for qi, qj, value in product(POSITIONS, POSITIONS, VALUES):
        literals = [
            mapping_to_int[proposition(value, mi, mj, qi, qj)]
            for mi, mj in product(POSITIONS, POSITIONS)
        ]
        formula.extend(exactly_one(literals))
    return formula


def clue_constraints(board: Board) -> CNF:
    return [
        [literal(board[row][col], row, col)]
        for row, col in product(INDICES, INDICES)
        if board[row][col] != 0
    ]


def build_formula(board: Board) -> CNF:
    return (
        cell_constraints()
        + row_constraints()
        + column_constraints()
        + quadrant_constraints()
        + clue_constraints(board)
    )
