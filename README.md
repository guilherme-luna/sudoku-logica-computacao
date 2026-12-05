# Sudoku via SAT

Atividade de Lógica para Computação (Prof. Alexandre Arruda): resolve Sudoku
9x9 reduzindo o problema à Forma Normal Conjuntiva e usando o Glucose4.

## Sudoku de entrada

```
5 3 . | . 7 . | . . .
6 . . | 1 9 5 | . . .
. 9 8 | . . . | . 6 .
------+-------+------
8 . . | . 6 . | . . 3
4 . . | 8 . 3 | . . 1
7 . . | . 2 . | . . 6
------+-------+------
. 6 . | . . . | 2 8 .
. . . | 4 1 9 | . . 5
. . . | . 8 . | . 7 9
```

## Como executar

Requer Python 3.10 ou superior.

    python -m venv .venv
    source .venv/bin/activate           # Linux/macOS
    .venv\Scripts\activate              # Windows
    pip install -r requirements.txt
    python main.py                      # janela gráfica
    python main.py --apresentacao       # apresentação passo a passo
    python main.py --cli                # terminal, Sudoku do enunciado
    python main.py --cli -t impossivel  # caso UNSAT
    python main.py --cli -t vazio       # várias soluções
    python main.py --cli -t dificil     # sudoku "mais difícil do mundo" (Inkala, 2012)

## Estrutura

| Arquivo     | Responsabilidade                              |
|-------------|-----------------------------------------------|
| `board.py`  | Tabuleiro de entrada, validação e impressão   |
| `sudoku_model.py` | Variáveis proposicionais e restrições em CNF  |
| `solver.py` | Glucose4, decodificação, verificação da solução e teste de unicidade |
| `gui.py`    | Janela gráfica (Tkinter)                      |
| `apresentacao.py` | Apresentação: variáveis, restrições e resolução ao vivo |
| `main.py`   | Execução                                      |

## Modelagem

729 variáveis. Cada célula, linha, coluna e quadrante usa a restrição
"exatamente um". Com as 30 pistas do enunciado, são 12.018 cláusulas.
A janela gráfica e o modo `--cli` mostram esses números e o tempo do solver.

## Vídeo

Link: (adicionar)
