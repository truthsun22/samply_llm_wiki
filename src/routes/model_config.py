from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from src.database.base import SessionLocal
from src.database import crud
from src.models.schemas import (
    ModelConfig,
    ModelConfigCreate,
    ModelConfigUpdate,
    ConnectionTestResult
)
from src.services.model_test import test_model_connection

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/model-configs/", response_model=ModelConfig)
async def create_model_config(config: ModelConfigCreate, db: Session = Depends(get_db)):
    existing_config = crud.get_model_config_by_name(db, name=config.name)
    if existing_config:
        raise HTTPException(status_code=400, detail="配置名称已存在")

    test_result = await test_model_connection(config)
    if not test_result.success:
        raise HTTPException(status_code=400, detail=f"模型连接测试失败: {test_result.message}")

    return crud.create_model_config(db=db, config=config)


@router.get("/model-configs/", response_model=list[ModelConfig])
def read_model_configs(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    configs = crud.get_all_model_configs(db, skip=skip, limit=limit)
    return configs


@router.get("/model-configs/{config_id}", response_model=ModelConfig)
def read_model_config(config_id: int, db: Session = Depends(get_db)):
    db_config = crud.get_model_config(db, config_id=config_id)
    if db_config is None:
        raise HTTPException(status_code=404, detail="配置不存在")
    return db_config


@router.put("/model-configs/{config_id}", response_model=ModelConfig)
async def update_model_config(
    config_id: int,
    config_update: ModelConfigUpdate,
    db: Session = Depends(get_db)
):
    db_config = crud.get_model_config(db, config_id=config_id)
    if db_config is None:
        raise HTTPException(status_code=404, detail="配置不存在")

    if config_update.name:
        existing_config = crud.get_model_config_by_name(db, name=config_update.name)
        if existing_config and existing_config.id != config_id:
            raise HTTPException(status_code=400, detail="配置名称已存在")

    if config_update.provider_type or config_update.base_url or config_update.model_name or config_update.api_key:
        test_config = ModelConfigCreate(
            name=config_update.name or db_config.name,
            model_type=config_update.model_type or db_config.model_type,
            provider_type=config_update.provider_type or db_config.provider_type,
            base_url=config_update.base_url or db_config.base_url,
            model_name=config_update.model_name or db_config.model_name,
            api_key=config_update.api_key or db_config.api_key,
            description=config_update.description or db_config.description,
        )
        test_result = await test_model_connection(test_config)
        if not test_result.success:
            raise HTTPException(status_code=400, detail=f"模型连接测试失败: {test_result.message}")

    updated_config = crud.update_model_config(db=db, config_id=config_id, config_update=config_update)
    return updated_config


@router.delete("/model-configs/{config_id}", response_model=ModelConfig)
def delete_model_config(config_id: int, db: Session = Depends(get_db)):
    db_config = crud.delete_model_config(db, config_id=config_id)
    if db_config is None:
        raise HTTPException(status_code=404, detail="配置不存在")
    return db_config


@router.post("/model-configs/test", response_model=ConnectionTestResult)
async def test_connection(config: ModelConfigCreate):
    return await test_model_connection(config)