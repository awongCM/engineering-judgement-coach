"""Provider-neutral LLM interface. Vendor SDKs live only in concrete provider modules."""

from abc import ABC, abstractmethod
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class _LLMModel(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")


class LLMMessage(_LLMModel):
    role: Literal["system", "user", "assistant"]
    content: str


class LLMRequest(_LLMModel):
    messages: tuple[LLMMessage, ...] = Field(min_length=1)
    model: str | None = None
    temperature: float = Field(default=0.2, ge=0.0, le=2.0)
    max_tokens: int | None = Field(default=None, gt=0)


class TokenUsage(_LLMModel):
    input_tokens: int = Field(ge=0)
    output_tokens: int = Field(ge=0)


class LLMResponse(_LLMModel):
    content: str
    model: str
    provider: str
    usage: TokenUsage | None = None


class LLMProviderError(Exception):
    """A provider is misconfigured or a completion request failed."""


class LLMProvider(ABC):
    name: str

    @abstractmethod
    async def complete(self, request: LLMRequest) -> LLMResponse:
        """Return a completion for `request`; raise LLMProviderError on failure."""
