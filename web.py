from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import uvicorn

from board import TABULEIROS, Board
from solver import format_stats, solve

STATIC_DIR = Path(__file__).parent / "static"

app = FastAPI(title="Sudoku SAT")
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


class SolveRequest(BaseModel):
    board: Board


@app.get("/")
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/api/boards")
def get_boards() -> dict[str, Board]:
    return TABULEIROS


@app.post("/api/solve")
def solve_board(request: SolveRequest) -> dict[str, object]:
    try:
        result = solve(request.board)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error

    return {
        "solution": result.solution,
        "unique": result.unique,
        "variables": result.variables,
        "clauses": result.clauses,
        "ms": result.ms,
        "stats": format_stats(result),
    }


def run(host: str = "127.0.0.1", port: int = 8000) -> None:
    """Inicia o servidor web FastAPI com Uvicorn."""
    uvicorn.run(app, host=host, port=port)


if __name__ == "__main__":
    run()
