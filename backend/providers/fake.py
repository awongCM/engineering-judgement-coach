"""Deterministic, offline LLM provider for tests and local development."""

from collections import deque
from collections.abc import Sequence

from backend.providers.base import LLMProvider, LLMRequest, LLMResponse


class FakeLLMProvider(LLMProvider):
    name = "fake"

    def __init__(self, default_model: str, responses: Sequence[str] | None = None) -> None:
        self._default_model = default_model
        self._responses: deque[str] = deque(responses or ())
        self.requests: list[LLMRequest] = []

    async def complete(self, request: LLMRequest) -> LLMResponse:
        self.requests.append(request)
        content = self._responses.popleft() if self._responses else self._echo(request)
        return LLMResponse(
            content=content,
            model=request.model or self._default_model,
            provider=self.name,
        )

    @staticmethod
    def _echo(request: LLMRequest) -> str:
        last_user_message = next(
            (message.content for message in reversed(request.messages) if message.role == "user"),
            "",
        )
        return f"[fake] {last_user_message}"
