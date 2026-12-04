import argparse

from board import TABULEIROS, Board, format_board
from solver import has_unique_solution, solve


def run_cli(board: Board) -> None:
    try:
        print("Tabuleiro inicial:")
        solution = solve(board)
    except ValueError as error:
        print(f"Entrada inválida: {error}")
        return

    print(format_board(board))
    if solution is None:
        print("\nO tabuleiro não possui solução (UNSAT).")
        return

    print("\nSolução:")
    print(format_board(solution))
    unique = has_unique_solution(board)
    print(f"\nA solução é {'única' if unique else 'múltipla'}.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Resolve Sudoku com SAT.")
    parser.add_argument("--cli", action="store_true", help="roda só no terminal")
    parser.add_argument("-t", "--tabuleiro", choices=TABULEIROS, default="enunciado",
                        help="tabuleiro usado no modo --cli")
    args = parser.parse_args()

    if args.cli:
        run_cli(TABULEIROS[args.tabuleiro])
    else:
        from gui import run
        run()


if __name__ == "__main__":
    main()
