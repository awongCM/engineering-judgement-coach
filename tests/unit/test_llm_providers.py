import asyncio

import pytest
from pydantic import ValidationError

from backend.config import Settings
from backend.providers.base import LLMMessage, LLMProvider, LLMProviderError, LLMRequest
from backend.providers.factory import create_llm_provider
from backend.providers.fake import FakeLLMProvider


def _request(*contents: str, model: str | None = None) -> LLMRequest:
    return LLMRequest(
        messages=tuple(LLMMessage(role="user", content=content) for content in contents),
        model=model,
    )


def test_fake_returns_scripted_responses_in_order_then_echoes() -> None:
    provider = FakeLLMProvider(default_model="fake-model", responses=["first", "second"])

    contents = [asyncio.run(provider.complete(_request("hi"))).content for _ in range(3)]

    assert contents == ["first", "second", "[fake] hi"]


def test_fake_echoes_last_user_message() -> None:
    provider = FakeLLMProvider(default_model="fake-model")
    request = LLMRequest(
        messages=(
            LLMMessage(role="system", content="You are a tutor."),
            LLMMessage(role="user", content="Explain the GIL."),
            LLMMessage(role="assistant", content="What do you already know?"),
            LLMMessage(role="user", content="It is a lock."),
        )
    )

    response = asyncio.run(provider.complete(request))

    assert response.content == "[fake] It is a lock."
    assert response.provider == "fake"


def test_fake_records_requests() -> None:
    provider = FakeLLMProvider(default_model="fake-model")
    request = _request("hello")

    asyncio.run(provider.complete(request))

    assert provider.requests == [request]


def test_fake_uses_requested_model_or_default() -> None:
    provider = FakeLLMProvider(default_model="fake-model")

    assert asyncio.run(provider.complete(_request("a"))).model == "fake-model"
    assert asyncio.run(provider.complete(_request("a", model="other"))).model == "other"


def test_request_requires_at_least_one_message() -> None:
    with pytest.raises(ValidationError, match="messages"):
        LLMRequest(messages=())


def test_request_rejects_out_of_range_temperature() -> None:
    with pytest.raises(ValidationError, match="temperature"):
        LLMRequest(messages=(LLMMessage(role="user", content="x"),), temperature=3.0)


def test_message_rejects_unknown_role() -> None:
    with pytest.raises(ValidationError, match="role"):
        LLMMessage(role="tool", content="x")  # type: ignore[arg-type]


def test_factory_returns_fake_provider_with_configured_model() -> None:
    provider = create_llm_provider(Settings(_env_file=None, llm_model="tutor-model"))

    assert isinstance(provider, FakeLLMProvider)
    assert isinstance(provider, LLMProvider)
    assert asyncio.run(provider.complete(_request("x"))).model == "tutor-model"


def test_factory_rejects_unsupported_provider() -> None:
    with pytest.raises(LLMProviderError, match="Unsupported LLM_PROVIDER 'openai'"):
        create_llm_provider(Settings(_env_file=None, llm_provider="openai"))
