from enum import Enum
from pydantic import BaseModel, Field
from typing import Optional


class ModelType(str, Enum):
    LLM = "llm"
    MULTIMODAL = "multimodal"
    VECTOR = "vector"


class ProviderType(str, Enum):
    OPENAI = "openai"
    OLLAMA = "ollama"


class ModelConfigBase(BaseModel):
    name: str = Field(..., description="模型名称")
    model_type: ModelType = Field(..., description="模型类型")
    provider_type: ProviderType = Field(..., description="供应商类型")
    base_url: str = Field(..., description="模型地址")
    model_name: str = Field(..., description="模型名称（如gpt-4, llama3）")
    api_key: Optional[str] = Field(None, description="API密钥")
    description: Optional[str] = Field(None, description="模型描述")


class ModelConfigCreate(ModelConfigBase):
    pass


class ModelConfigUpdate(BaseModel):
    name: Optional[str] = None
    model_type: Optional[ModelType] = None
    provider_type: Optional[ProviderType] = None
    base_url: Optional[str] = None
    model_name: Optional[str] = None
    api_key: Optional[str] = None
    description: Optional[str] = None


class ModelConfig(ModelConfigBase):
    id: int
    is_active: bool = True

    class Config:
        from_attributes = True


class ConnectionTestResult(BaseModel):
    success: bool
    message: str
    latency_ms: Optional[float] = None
    model_info: Optional[dict] = None