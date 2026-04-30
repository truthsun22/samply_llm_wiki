from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from src.routes import model_config
from src.database.base import engine, Base

Base.metadata.create_all(bind=engine)

app = FastAPI(title="模型配置管理服务", version="1.0.0")

app.include_router(model_config.router, prefix="/api", tags=["模型配置"])

app.mount("/static", StaticFiles(directory="src/static"), name="static")

@app.get("/")
async def read_root():
    return FileResponse("src/static/index.html")