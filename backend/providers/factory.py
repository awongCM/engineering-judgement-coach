"""Maps configuration to a concrete LLM provider."""

from backend.config import Settings
from backend.providers.base import LLMProvider, LLMProviderError
from backend.providers.fake import FakeLLMProvider


def create_llm_provider(settings: Settings) -> LLMProvider:
    if settings.llm_provider == FakeLLMProvider.name:
        return FakeLLMProvider(default_model=settings.llm_model)
    raise LLMProviderError(
        f"Unsupported LLM_PROVIDER '{settings.llm_provider}'. Supported: {FakeLLMProvider.name}"
    )
