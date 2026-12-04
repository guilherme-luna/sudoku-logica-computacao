# Sudoku via SAT

Atividade de Lógica para Computação (Prof. Alexandre Arruda): resolve Sudoku
9x9 reduzindo o problema à Forma Normal Conjuntiva e usando o Glucose4.

## Como executar

    python -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    python main.py                      # janela gráfica
    python main.py --cli                # terminal, Sudoku do enunciado
    python main.py --cli -t impossivel  # caso UNSAT
    python main.py --cli -t vazio       # várias soluções

## Estrutura

| Arquivo     | Responsabilidade                              |
|-------------|-----------------------------------------------|
| `board.py`  | Tabuleiro de entrada, validação e impressão   |
| `sudoku_model.py` | Variáveis proposicionais e restrições em CNF  |
| `solver.py` | Glucose4, decodificação e teste de unicidade  |
| `gui.py`    | Janela gráfica (Tkinter)                      |
| `main.py`   | Execução                                      |

## Modelagem

729 variáveis. Cada célula, linha, coluna e quadrante usa a restrição
"exatamente um". Com as 30 pistas do enunciado, são 12.018 cláusulas.

## Vídeo

Link: (adicionar)
