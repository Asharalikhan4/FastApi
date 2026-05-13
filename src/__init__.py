from fastapi import FastAPI
from src.books.routes import book_router
from contextlib import asynccontextmanager
from src.db.main import init_db 

@asynccontextmanager
async def life_span(app: FastAPI):
    print("Server is starting")
    await init_db()
    yield
    print("Server has been stopped")

version = "v1"

app = FastAPI(
    title="FastApi",
    description="FastApi Learning",
    version=version,
    lifespan=life_span
)

@app.get("/api-health")
def api_check():
    return {"message": "Api is working fine"}

app.include_router(book_router, prefix=f"/api/{version}/books")
