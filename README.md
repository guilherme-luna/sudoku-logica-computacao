# Sudoku via SAT

Atividade de Lógica para Computação (Prof. Alexandre Arruda): resolve Sudoku
9x9 reduzindo o problema à Forma Normal Conjuntiva e usando o Glucose4.

**Equipe:** Guilherme Cardoso, Guilherme Marques e Kauã Lima.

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
    python main.py --web                # página web em http://127.0.0.1:8000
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
| `web.py` + `static/` | Página web (FastAPI): mesma resolução no navegador |
| `main.py`   | Execução                                      |

## Modelagem

729 variáveis. Cada célula, linha, coluna e quadrante usa a restrição
"exatamente um". Com as 30 pistas do enunciado, são 12.018 cláusulas.
A janela gráfica e o modo `--cli` mostram esses números e o tempo do solver.

### Continuação do notebook da aula

O ponto de partida é o notebook *SUDOKU EM LÓGICA PARA COMPUTAÇÃO*, feito em sala.
Mantivemos dele:

- o nome das variáveis, `f"{value}_{matrix_i}_{matrix_j}_{quadrant_i}_{quadrant_j}"`
  (ex.: `7_1_2_3_2` = valor 7 na posição (1,2) do quadrante (3,2));
- os dicionários `mapping_to_int` / `mapping_from_int`, numerando as 729 variáveis
  a partir de 1 na mesma ordem do notebook;
- as restrições de célula: pelo menos um valor e no máximo um valor;
- o solver `Glucose4` do python-sat.

O que acrescentamos:

- cada valor exatamente uma vez por linha, coluna e quadrante
  (linha global = `(quadrant_i - 1) * 3 + matrix_i`, coluna global = `(quadrant_j - 1) * 3 + matrix_j`);
- as pistas do tabuleiro como cláusulas unitárias;
- a decodificação do modelo com `mapping_from_int` para a grade 9x9;
- a verificação da solução e o teste de unicidade (cláusula que proíbe a solução encontrada).

### Por que cláusulas "redundantes"

Bastaria "pelo menos um" por célula mais "no máximo um" por linha, coluna e
quadrante: 8.829 cláusulas (mais as pistas). Usamos "exatamente um" em tudo,
o que acrescenta cláusulas logicamente redundantes, mas que ajudam o solver
a propagar mais cedo. No sudoku do Inkala, medido com `accum_stats()` do Glucose4:

| Codificação | Cláusulas | Conflitos | Decisões |
|-------------|-----------|-----------|----------|
| mínima      | 8.850     | 187       | 296      |
| atual       | 12.009    | 14        | 32       |

## Vídeo

Link: (adicionar)
