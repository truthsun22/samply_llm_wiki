from sqlalchemy import Column, Integer, String, Boolean, Enum as SqlEnum
from .base import Base
from src.models.schemas import ModelType, ProviderType


class ModelConfigDB(Base):
    __tablename__ = "model_configs"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    model_type = Column(SqlEnum(ModelType), nullable=False)
    provider_type = Column(SqlEnum(ProviderType), nullable=False)
    base_url = Column(String, nullable=False)
    model_name = Column(String, nullable=False)
    api_key = Column(String, nullable=True)
    description = Column(String, nullable=True)
    is_active = Column(Boolean, default=True)