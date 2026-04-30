import time
from typing import Optional
from openai import OpenAI
from openai.types.chat import ChatCompletion
from src.models.schemas import ModelConfigCreate, ProviderType, ConnectionTestResult


async def test_openai_connection(config: ModelConfigCreate) -> ConnectionTestResult:
    start_time = time.time()
    try:
        client = OpenAI(
            base_url=config.base_url,
            api_key=config.api_key or "placeholder_key"
        )

        response: ChatCompletion = client.chat.completions.create(
            model=config.model_name,
            messages=[{"role": "user", "content": "Hello"}],
            max_tokens=5
        )

        latency_ms = (time.time() - start_time) * 1000
        return ConnectionTestResult(
            success=True,
            message=f"成功连接到模型 {config.model_name}",
            latency_ms=round(latency_ms, 2),
            model_info={
                "id": response.id,
                "model": response.model,
                "finish_reason": response.choices[0].finish_reason
            }
        )
    except Exception as e:
        latency_ms = (time.time() - start_time) * 1000
        return ConnectionTestResult(
            success=False,
            message=f"连接失败: {str(e)}",
            latency_ms=round(latency_ms, 2)
        )


async def test_ollama_connection(config: ModelConfigCreate) -> ConnectionTestResult:
    start_time = time.time()
    try:
        client = OpenAI(
            base_url=f"{config.base_url}/v1",
            api_key="ollama"
        )

        response: ChatCompletion = client.chat.completions.create(
            model=config.model_name,
            messages=[{"role": "user", "content": "Hello"}],
            max_tokens=5
        )

        latency_ms = (time.time() - start_time) * 1000
        return ConnectionTestResult(
            success=True,
            message=f"成功连接到Ollama模型 {config.model_name}",
            latency_ms=round(latency_ms, 2),
            model_info={
                "id": response.id,
                "model": response.model,
                "finish_reason": response.choices[0].finish_reason
            }
        )
    except Exception as e:
        latency_ms = (time.time() - start_time) * 1000
        return ConnectionTestResult(
            success=False,
            message=f"连接失败: {str(e)}",
            latency_ms=round(latency_ms, 2)
        )


async def test_model_connection(config: ModelConfigCreate) -> ConnectionTestResult:
    if config.provider_type == ProviderType.OPENAI:
        return await test_openai_connection(config)
    elif config.provider_type == ProviderType.OLLAMA:
        return await test_ollama_connection(config)
    else:
        return ConnectionTestResult(
            success=False,
            message=f"不支持的供应商类型: {config.provider_type}"
        )