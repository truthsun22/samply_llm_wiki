from fastapi import FastAPI
from src.routes import model_config
from src.database.base import engine, Base

Base.metadata.create_all(bind=engine)

app = FastAPI(title="模型配置管理服务", version="1.0.0")

app.include_router(model_config.router, prefix="/api", tags=["模型配置"])