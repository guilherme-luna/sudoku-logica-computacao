
import tkinter as tk
from itertools import product

from board import BOX, INDICES, SUDOKU_ENUNCIADO, TABULEIROS, Board
from solver import has_unique_solution, solve

CLUE_COLOR = "black"
SOLVED_COLOR = "#1565c0"


class SudokuApp:
    def __init__(self, root: tk.Tk) -> None:
        root.title("Sudoku SAT")
        root.resizable(False, False)

        grid = tk.Frame(root, bg="black", padx=2, pady=2)
        grid.pack(padx=12, pady=12)
        only_digit = (root.register(self._is_valid_key), "%P")

        self.cells: dict[tuple[int, int], tk.Entry] = {}
        for row, col in product(INDICES, INDICES):
            entry = tk.Entry(
                grid, width=2, justify="center", font=("Helvetica", 20),
                relief="flat", validate="key", validatecommand=only_digit,
            )
            entry.grid(
                row=row, column=col, ipady=4,
                padx=(3 if col and col % BOX == 0 else 1, 0),
                pady=(3 if row and row % BOX == 0 else 1, 0),
            )
            self.cells[row, col] = entry

        buttons = tk.Frame(root)
        buttons.pack()
        actions = (
            ("Resolver", self.on_solve),
            ("Enunciado", lambda: self.show(TABULEIROS["enunciado"])),
            ("Impossível", lambda: self.show(TABULEIROS["impossivel"])),
            ("Limpar", lambda: self.show(TABULEIROS["vazio"])),
        )
        for text, command in actions:
            tk.Button(buttons, text=text, command=command).pack(side="left", padx=4)

        self.status = tk.StringVar()
        tk.Label(root, textvariable=self.status, wraplength=360).pack(pady=10)

        self.clues: Board = []
        self.solved = False
        self.show(SUDOKU_ENUNCIADO)

    @staticmethod
    def _is_valid_key(text: str) -> bool:
        return text == "" or (len(text) == 1 and text in "123456789")

    def show(self, board: Board, clues: Board | None = None) -> None:
        self.clues = clues or board
        self.solved = clues is not None
        for (row, col), entry in self.cells.items():
            entry.delete(0, "end")
            if board[row][col]:
                entry.insert(0, str(board[row][col]))
            is_clue = self.clues[row][col] or not self.solved
            entry.config(fg=CLUE_COLOR if is_clue else SOLVED_COLOR)
        self.status.set("")

    def read(self) -> Board:
        return [[int(self.cells[r, c].get() or 0) for c in INDICES] for r in INDICES]

    def on_solve(self) -> None:
        board = self.read()
        try:
            solution = solve(board)
            if solution is None:
                self.status.set("Sem solução (UNSAT).")
                return
            if self.solved and board == solution:
                return  # tabuleiro já resolvido e sem edições
            unique = has_unique_solution(board)
        except ValueError as error:
            self.status.set(f"Entrada inválida: {error}")
            return
        self.show(solution, clues=board)
        self.status.set("Solução única." if unique else "Há múltiplas soluções; esta é uma delas.")


def run() -> None:
    root = tk.Tk()
    SudokuApp(root)
    root.mainloop()
