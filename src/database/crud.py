from sqlalchemy.orm import Session
from src.models.schemas import ModelConfigCreate, ModelConfigUpdate
from src.database.models import ModelConfigDB


def get_model_config(db: Session, config_id: int):
    return db.query(ModelConfigDB).filter(ModelConfigDB.id == config_id).first()


def get_model_config_by_name(db: Session, name: str):
    return db.query(ModelConfigDB).filter(ModelConfigDB.name == name).first()


def get_all_model_configs(db: Session, skip: int = 0, limit: int = 100):
    return db.query(ModelConfigDB).offset(skip).limit(limit).all()


def create_model_config(db: Session, config: ModelConfigCreate):
    db_config = ModelConfigDB(
        name=config.name,
        model_type=config.model_type,
        provider_type=config.provider_type,
        base_url=config.base_url,
        model_name=config.model_name,
        api_key=config.api_key,
        description=config.description,
    )
    db.add(db_config)
    db.commit()
    db.refresh(db_config)
    return db_config


def update_model_config(db: Session, config_id: int, config_update: ModelConfigUpdate):
    db_config = get_model_config(db, config_id)
    if not db_config:
        return None

    update_data = config_update.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_config, key, value)

    db.commit()
    db.refresh(db_config)
    return db_config


def delete_model_config(db: Session, config_id: int):
    db_config = get_model_config(db, config_id)
    if not db_config:
        return None

    db.delete(db_config)
    db.commit()
    return db_config