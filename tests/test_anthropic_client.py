"""Tests for the Anthropic client."""

import asyncio
from types import SimpleNamespace as NS
from unittest.mock import AsyncMock

import pytest

from src.ai.client import AnthropicClient
from src.models import AIConfig


def make(monkeypatch, key="k", token=None, **config):
    for name, value in (("ANTHROPIC_API_KEY", key), ("ANTHROPIC_AUTH_TOKEN", token)):
        monkeypatch.setenv(name, value) if value else monkeypatch.delenv(name, raising=False)
    return AnthropicClient(AIConfig(
        provider="anthropic", model="claude-sonnet-5-6", api_key_env="ANTHROPIC_API_KEY", **config
    ))


def answer(client, *blocks, stop_reason="end_turn"):
    client.client = NS(messages=NS(create=AsyncMock(return_value=NS(
        content=list(blocks), stop_reason=stop_reason, usage=NS(input_tokens=1, output_tokens=1)
    ))))
    return asyncio.run(client.complete("s", "u", temperature=0.3))


def test_reads_the_text_after_thinking_and_sends_no_temperature(monkeypatch):
    client = make(monkeypatch, effort="low")
    assert answer(client, NS(type="thinking", thinking=""), NS(type="text", text="{}")) == "{}"
    sent = client.client.messages.create.call_args.kwargs
    assert "temperature" not in sent
    assert sent["output_config"] == {"effort": "low"}


@pytest.mark.parametrize("stop_reason", ["refusal", "max_tokens"])
def test_a_refused_or_cut_off_answer_is_an_error(monkeypatch, stop_reason):
    with pytest.raises(ValueError, match=stop_reason):
        answer(make(monkeypatch), NS(type="text", text='{"a"'), stop_reason=stop_reason)


def test_signs_in_with_a_token_only_without_a_key(monkeypatch):
    assert make(monkeypatch, key=None, token="t").client.auth_headers == {"Authorization": "Bearer t"}
    assert make(monkeypatch, key="k", token="t").client.api_key == "k"
    with pytest.raises(ValueError, match="Missing API key"):
        make(monkeypatch, key=None)
