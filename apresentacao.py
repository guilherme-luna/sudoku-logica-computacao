import tkinter as tk

from board import SUDOKU_ENUNCIADO
from gui import SudokuApp
from sudoku_model import (
    cell_constraints,
    clue_constraints,
    column_constraints,
    mapping_from_int,
    mapping_to_int,
    proposition,
    quadrant_constraints,
    row_constraints,
)

EQUIPE: list[str] = ["Guilherme Cardoso", "Guilherme Marques", "Kauã Lima"]

TITLE = ("Helvetica", 22, "bold")
TEXT = ("Helvetica", 13)
MONO = ("Courier", 12)
WIDTH = 620


def clause_text(clause: list[int]) -> str:
    return " ∨ ".join(("¬" if lit < 0 else "") + mapping_from_int[abs(lit)] for lit in clause)


def label(parent: tk.Misc, text: str, font=TEXT, **kw) -> None:
    tk.Label(parent, text=text, font=font, wraplength=WIDTH, justify="left", **kw).pack(
        anchor="w", pady=4
    )


def capa(frame: tk.Frame) -> None:
    tk.Label(frame, text="Sudoku via SAT", font=("Helvetica", 30, "bold")).pack(pady=(60, 10))
    tk.Label(frame, text="Lógica para Computação · Prof. Alexandre Arruda", font=TEXT).pack()
    tk.Label(frame, text="Modelagem em lógica proposicional + solver Glucose4 (python-sat)",
             font=TEXT).pack(pady=10)
    if EQUIPE:
        tk.Label(frame, text="Equipe: " + ", ".join(EQUIPE), font=TEXT).pack(pady=20)


def variaveis(frame: tk.Frame) -> None:
    label(frame, "1. Variáveis proposicionais", TITLE)
    label(frame, "Cada variável diz: \"o valor v está na posição (mi, mj) do quadrante (qi, qj)\". "
                 "O tabuleiro tem 9 quadrantes 3x3, e cada posição vai de 1 a 3.")
    name = proposition(7, 1, 2, 3, 2)
    label(frame, f"{name}  =  7 na posição (1,2) do quadrante (3,2)  →  inteiro {mapping_to_int[name]}",
          MONO, fg="#1565c0")
    label(frame, "O solver só entende inteiros, então mapping_to_int numera os nomes "
                 "e mapping_from_int faz o caminho de volta ao decodificar o modelo.")
    label(frame, f"9 valores × 81 células = {len(mapping_to_int)} variáveis.", TEXT, fg="#1565c0")


def restricoes(frame: tk.Frame) -> None:
    label(frame, "2. Restrições (CNF)", TITLE)
    label(frame, "\"Exatamente um\" = pelo menos um (uma cláusula com 9 literais) "
                 "+ no máximo um (36 cláusulas ¬a ∨ ¬b, uma por par).")
    cells = cell_constraints()
    groups = (
        ("Célula: cada célula tem exatamente um valor", cells),
        ("Linha: cada valor aparece exatamente uma vez por linha", row_constraints()),
        ("Coluna: cada valor aparece exatamente uma vez por coluna", column_constraints()),
        ("Quadrante: cada valor aparece exatamente uma vez por quadrante", quadrant_constraints()),
        ("Pistas do enunciado: cláusulas unitárias", clue_constraints(SUDOKU_ENUNCIADO)),
    )
    total = 0
    for text, clauses in groups:
        total += len(clauses)
        label(frame, f"• {text}: {len(clauses):,} cláusulas".replace(",", "."))
    label(frame, f"Total: {total:,} cláusulas".replace(",", "."), TEXT, fg="#1565c0")
    label(frame, "Exemplo (célula 1,1 não tem 1 e 2 ao mesmo tempo):")
    label(frame, clause_text(cells[1]), MONO, fg="#1565c0")
    label(frame, "Parte dessas cláusulas é redundante (o mínimo seria 8.829 + pistas), "
                 "mas ajuda o solver: no sudoku do Inkala, 14 conflitos contra 187 da versão mínima.")


def resolucao(frame: tk.Frame) -> None:
    label(frame, "3. Resolução ao vivo", TITLE)
    label(frame, "Unicidade: depois da primeira solução, adicionamos uma cláusula que a proíbe. "
                 "Se o solver ainda achar modelo, existe outra solução.")
    SudokuApp(frame)


STEPS = (capa, variaveis, restricoes, resolucao)


class Presentation:
    def __init__(self, root: tk.Tk) -> None:
        self.frames = []
        for build in STEPS:
            frame = tk.Frame(root, padx=24, pady=12)
            # todos na mesma célula: a janela fica do tamanho do maior passo
            frame.grid(row=0, column=0, sticky="nsew")
            build(frame)
            self.frames.append(frame)

        nav = tk.Frame(root)
        nav.grid(row=1, column=0, sticky="ew", padx=24, pady=12)
        tk.Button(nav, text="◀ Anterior", command=lambda: self.go(-1)).pack(side="left")
        tk.Button(nav, text="Próximo ▶", command=lambda: self.go(1)).pack(side="right")
        self.counter = tk.StringVar()
        tk.Label(nav, textvariable=self.counter).pack()
        root.bind("<Left>", lambda e: self.on_arrow(e, -1))
        root.bind("<Right>", lambda e: self.on_arrow(e, 1))

        self.index = 0
        self.go(0)

    def on_arrow(self, event: tk.Event, delta: int) -> None:
        if not isinstance(event.widget, tk.Entry):  # setas dentro da grade não trocam de passo
            self.go(delta)

    def go(self, delta: int) -> None:
        self.index = max(0, min(len(self.frames) - 1, self.index + delta))
        self.frames[self.index].tkraise()
        self.counter.set(f"{self.index + 1} / {len(self.frames)}")


def run() -> None:
    root = tk.Tk()
    root.title("Sudoku SAT · Apresentação")
    root.resizable(False, False)
    Presentation(root)
    root.mainloop()


if __name__ == "__main__":
    run()
