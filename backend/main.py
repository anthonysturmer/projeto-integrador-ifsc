from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from database import criar_tabelas
from routers import auth, cards, favorites

BASE_DIR = Path(__file__).resolve().parent

@asynccontextmanager
async def lifespan(app: FastAPI):
    criar_tabelas()
    yield

app = FastAPI(
    title="Guia de Florianópolis",
    lifespan=lifespan,
)


IMAGES_DIR = BASE_DIR / "imagens"

app.mount(
    "/imagens",
    StaticFiles(directory=str(IMAGES_DIR)),
    name="images",
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5500",
        "http://127.0.0.1:5500",
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_methods=["GET", "POST", "DELETE"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(cards.router)
app.include_router(favorites.router)


DIST_DIR = BASE_DIR.parent / "frontend" / "dist"

if not (DIST_DIR / "index.html").is_file():
    raise RuntimeError(
        f"Frontend não encontrado em {DIST_DIR}. "
        "Execute 'npm run build' na pasta frontend."
    )

app.mount(
    "/",
    StaticFiles(directory=str(DIST_DIR), html=True),
    name="frontend",
)