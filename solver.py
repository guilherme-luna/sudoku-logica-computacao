from time import perf_counter
from typing import NamedTuple

from pysat.solvers import Glucose4

from board import INDICES, SIZE, Board, validate_board
from sudoku_model import build_formula, local_to_global, mapping_from_int


class Result(NamedTuple):
    solution: Board | None  # None = sem solução (UNSAT)
    unique: bool
    variables: int
    clauses: int
    ms: float  # tempo da primeira chamada ao solver


def format_stats(result: Result) -> str:
    if result.solution is None:
        verdict = "sem solução (UNSAT)"
    else:
        verdict = "solução única" if result.unique else "várias soluções; esta é uma delas"
    clauses = f"{result.clauses:,}".replace(",", ".")  # 12.018, padrão brasileiro
    ms = f"{result.ms:.1f}".replace(".", ",")
    return f"{result.variables} variáveis · {clauses} cláusulas · {ms} ms · {verdict}"


def decode_model(model: list[int]) -> Board:
    board: Board = [[0] * SIZE for _ in INDICES]
    for lit in model:
        if lit > 0:
            value, mi, mj, qi, qj = map(int, mapping_from_int[lit].split("_"))
            row, col = local_to_global(qi, qj, mi, mj)
            board[row][col] = value
    return board


def check_solution(board: Board, solution: Board) -> None:
    validate_board(solution)  # sem repetição em linha, coluna e quadrante
    assert all(all(line) for line in solution), "solução com célula vazia"
    assert all(
        board[r][c] in (0, solution[r][c]) for r in INDICES for c in INDICES
    ), "solução não respeita as pistas"


def solve(board: Board) -> Result:
    validate_board(board)
    formula = build_formula(board)
    with Glucose4(bootstrap_with=formula) as solver:
        start = perf_counter()
        sat = solver.solve()
        ms = (perf_counter() - start) * 1000
        if not sat:
            return Result(None, False, len(mapping_from_int), len(formula), ms)
        model = solver.get_model()
        solution = decode_model(model)
        check_solution(board, solution)
        # Proíbe a solução encontrada: se ainda houver modelo, existe outra solução.
        solver.add_clause([-lit for lit in model if lit > 0])
        unique = not solver.solve()
    return Result(solution, unique, len(mapping_from_int), len(formula), ms)
