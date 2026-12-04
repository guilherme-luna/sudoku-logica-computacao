from pysat.solvers import Glucose4

from board import INDICES, SIZE, Board, validate_board
from sudoku_model import build_formula, local_to_global, mapping_from_int

def decode_model(model: list[int]) -> Board:
    board: Board = [[0] * SIZE for _ in INDICES]
    for lit in model:
        if lit > 0:
            value, mi, mj, qi, qj = map(int, mapping_from_int[lit].split("_"))
            row, col = local_to_global(qi, qj, mi, mj)
            board[row][col] = value
    return board


def solve(board: Board) -> Board | None:
    validate_board(board)
    with Glucose4(bootstrap_with=build_formula(board)) as solver:
        if not solver.solve():
            return None
        return decode_model(solver.get_model())


def has_unique_solution(board: Board) -> bool:
    validate_board(board)
    with Glucose4(bootstrap_with=build_formula(board)) as solver:
        if not solver.solve():
            raise ValueError("O tabuleiro não possui solução.")
        model = solver.get_model()
        solver.add_clause([-lit for lit in model if lit > 0])
        return not solver.solve()
