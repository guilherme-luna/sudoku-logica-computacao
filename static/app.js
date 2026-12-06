const SIZE = 9;
const BOX = 3;

const gridEl = document.getElementById("sudoku-grid");
const presetButtons = document.querySelectorAll(".btn-preset");
const btnSolve = document.getElementById("btn-solve");
const btnClearSolution = document.getElementById("btn-clear-solution");

const statusCard = document.getElementById("status-card");
const statusBadge = document.getElementById("status-badge");
const statusMessage = document.getElementById("status-message");
const metricsRow = document.getElementById("metrics-row");
const metricVars = document.getElementById("metric-vars");
const metricClauses = document.getElementById("metric-clauses");
const metricMs = document.getElementById("metric-ms");

const cells = Array.from({ length: SIZE }, () => Array(SIZE).fill(null));
let presets = {};
let activeCoords = null;

function formatIntBR(value) {
  return Number(value).toLocaleString("pt-BR");
}

function setStatus(kind, badgeText, messageHtml, metrics = null) {
  statusCard.className = `status-card is-${kind}`;
  statusBadge.textContent = badgeText;
  statusMessage.innerHTML = messageHtml;

  if (metrics) {
    metricVars.textContent = formatIntBR(metrics.variables);
    metricClauses.textContent = formatIntBR(metrics.clauses);
    metricMs.textContent = `${metrics.ms.toFixed(1).replace(".", ",")} ms`;
    metricsRow.hidden = false;
  } else {
    metricsRow.hidden = true;
  }
}

function buildGrid() {
  for (let row = 0; row < SIZE; row++) {
    for (let col = 0; col < SIZE; col++) {
      const input = document.createElement("input");
      input.type = "text";
      input.inputMode = "numeric";
      input.maxLength = 1;
      input.className = "cell";
      input.dataset.row = String(row);
      input.dataset.col = String(col);
      input.setAttribute("aria-label", `Linha ${row + 1}, Coluna ${col + 1}`);

      const boxIndex = Math.floor(row / BOX) + Math.floor(col / BOX);
      if (boxIndex % 2 === 1) {
        input.classList.add("box-alt");
      }

      input.addEventListener("focus", () => {
        activeCoords = [row, col];
        updateHighlights();
      });

      input.addEventListener("blur", () => {
        activeCoords = null;
        updateHighlights();
      });

      input.addEventListener("keydown", (event) => handleCellKey(event, row, col));
      input.addEventListener("input", () => {
        const clean = input.value.replace(/[^1-9]/g, "");
        input.value = clean ? clean.slice(-1) : "";
        input.classList.remove("is-solved");
        updateHighlights();
      });

      cells[row][col] = input;
      gridEl.appendChild(input);
    }
  }
}

function handleCellKey(event, row, col) {
  const moves = {
    ArrowUp: [-1, 0],
    ArrowDown: [1, 0],
    ArrowLeft: [0, -1],
    ArrowRight: [0, 1],
  };

  if (event.key in moves) {
    event.preventDefault();
    const [dr, dc] = moves[event.key];
    const nextRow = (row + dr + SIZE) % SIZE;
    const nextCol = (col + dc + SIZE) % SIZE;
    cells[nextRow][nextCol].focus();
    return;
  }

  if (event.key >= "1" && event.key <= "9") {
    event.preventDefault();
    const cell = cells[row][col];
    cell.value = event.key;
    cell.classList.remove("is-solved");
    updateHighlights();
    return;
  }

  if (event.key === "Backspace" || event.key === "Delete" || event.key === "0") {
    event.preventDefault();
    const cell = cells[row][col];
    cell.value = "";
    cell.classList.remove("is-solved");
    updateHighlights();
  }
}

function updateHighlights() {
  const activeVal = activeCoords ? cells[activeCoords[0]][activeCoords[1]].value : "";

  for (let r = 0; r < SIZE; r++) {
    for (let c = 0; c < SIZE; c++) {
      const cell = cells[r][c];
      cell.classList.remove("is-active", "is-peer", "is-match");

      if (!activeCoords) continue;
      const [ar, ac] = activeCoords;
      const sameBox =
        Math.floor(r / BOX) === Math.floor(ar / BOX) &&
        Math.floor(c / BOX) === Math.floor(ac / BOX);

      if (r === ar && c === ac) {
        cell.classList.add("is-active");
      } else if (activeVal && cell.value === activeVal) {
        cell.classList.add("is-match");
      } else if (r === ar || c === ac || sameBox) {
        cell.classList.add("is-peer");
      }
    }
  }
}

function renderBoard(board, clues = null) {
  for (let r = 0; r < SIZE; r++) {
    for (let c = 0; c < SIZE; c++) {
      const cell = cells[r][c];
      const val = board[r][c];
      cell.value = val ? String(val) : "";
      const isSolved = clues !== null && clues[r][c] === 0 && val !== 0;
      cell.classList.toggle("is-solved", isSolved);
    }
  }
  updateHighlights();
}

function readBoard() {
  return cells.map((row) => row.map((cell) => Number(cell.value) || 0));
}

function setActivePresetButton(name) {
  presetButtons.forEach((btn) => {
    btn.classList.toggle("is-active", btn.dataset.preset === name);
  });
}

function loadPreset(name) {
  const board = presets[name];
  if (!board) return;
  setActivePresetButton(name);
  renderBoard(board);
  setStatus(
    "idle",
    "Pronto",
    "Tabuleiro carregado. Clique em <strong>Resolver com SAT</strong> para executar o Glucose4."
  );
}

async function solveCurrentBoard() {
  const board = readBoard();
  btnSolve.disabled = true;
  btnSolve.textContent = "Resolvendo...";

  try {
    const response = await fetch("/api/solve", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ board }),
    });
    const data = await response.json();

    if (!response.ok) {
      setStatus("error", "Entrada inválida", data.detail || "Tabuleiro inválido.");
      return;
    }

    if (data.solution === null) {
      setStatus(
        "error",
        "UNSAT",
        "Nenhuma solução existe para este tabuleiro.",
        data
      );
      return;
    }

    renderBoard(data.solution, board);
    if (data.unique) {
      setStatus("success", "Solução única", "Modelo encontrado e unicidade comprovada.", data);
    } else {
      setStatus(
        "warning",
        "Múltiplas soluções",
        "Solução encontrada, mas existe pelo menos outro modelo válido.",
        data
      );
    }
  } catch (err) {
    setStatus("error", "Erro de conexão", "Não foi possível comunicar com o servidor FastAPI.");
  } finally {
    btnSolve.disabled = false;
    btnSolve.innerHTML = '<span class="btn-icon" aria-hidden="true">▶</span> Resolver com SAT';
  }
}

function clearSolvedCells() {
  for (let r = 0; r < SIZE; r++) {
    for (let c = 0; c < SIZE; c++) {
      const cell = cells[r][c];
      if (cell.classList.contains("is-solved")) {
        cell.value = "";
        cell.classList.remove("is-solved");
      }
    }
  }
  updateHighlights();
  setStatus("idle", "Solução limpa", "Apenas as pistas originais foram mantidas.");
}

async function loadInitialData() {
  try {
    const boardsRes = await fetch("/api/boards");
    presets = await boardsRes.json();
    loadPreset("enunciado");
  } catch (err) {
    setStatus("error", "Erro", "Falha ao carregar os dados iniciais do servidor.");
  }
}

buildGrid();

presetButtons.forEach((btn) => {
  btn.addEventListener("click", () => loadPreset(btn.dataset.preset));
});
btnSolve.addEventListener("click", solveCurrentBoard);
btnClearSolution.addEventListener("click", clearSolvedCells);

loadInitialData();
