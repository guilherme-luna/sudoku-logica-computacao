import argparse

from board import TABULEIROS, Board, format_board
from solver import format_stats, solve


def run_cli(board: Board) -> None:
    try:
        result = solve(board)
    except ValueError as error:
        print(f"Entrada inválida: {error}")
        return

    print("Tabuleiro inicial:")
    print(format_board(board))
    if result.solution is not None:
        print("\nSolução:")
        print(format_board(result.solution))
    print(f"\n{format_stats(result)}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Resolve Sudoku com SAT.")
    parser.add_argument("--cli", action="store_true", help="roda só no terminal")
    parser.add_argument("--apresentacao", action="store_true",
                        help="abre a apresentação passo a passo")
    parser.add_argument("--web", action="store_true", help="inicia a interface web")
    parser.add_argument("-t", "--tabuleiro", choices=TABULEIROS, default="enunciado",
                        help="tabuleiro usado no modo --cli")
    args = parser.parse_args()

    if args.cli:
        run_cli(TABULEIROS[args.tabuleiro])
    elif args.apresentacao:
        from apresentacao import run
        run()
    elif args.web:
        from web import run
        run()
    else:
        from gui import run
        run()


if __name__ == "__main__":
    main()
