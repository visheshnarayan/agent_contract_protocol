"""
acp/backend.py

Backend configuration for LLM inference.

Supports two backends:
  - "anthropic"        — Anthropic Claude API (default)
  - "openai_compatible" — any server exposing an OpenAI-compatible /v1/chat/completions
                          endpoint, including LM Studio and Ollama

LM Studio
  Default URL : http://localhost:1234/v1
  API key     : any string (e.g. "lm-studio")
  Model       : whatever is currently loaded in LM Studio
                (pass the exact model name shown in LM Studio's model picker,
                 or just leave it as-is — LM Studio ignores the model field
                 and uses whichever model is loaded)

Ollama
  Default URL : http://localhost:11434/v1
  API key     : any string (e.g. "ollama")
  Model       : the tag you pulled, e.g. "llama3.1:8b", "mistral", "qwen2.5:7b"
                Must match what `ollama list` shows.

Usage
-----
  # Anthropic (default)
  cfg = BackendConfig.anthropic()

  # LM Studio
  cfg = BackendConfig.lm_studio(model="your-loaded-model")

  # Ollama
  cfg = BackendConfig.ollama(model="llama3.1:8b")

  # Custom OpenAI-compatible endpoint
  cfg = BackendConfig(backend="openai_compatible",
                      base_url="http://my-server:8080/v1",
                      model="my-model",
                      api_key="secret")
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Literal, Optional


Backend = Literal["anthropic", "openai_compatible"]


@dataclass
class BackendConfig:
    """
    Encapsulates everything needed to make an LLM call regardless of backend.

    Pass this into RequestingAgent, RespondingAgent, and MCPSession so all
    three use the same inference endpoint during an experiment run.
    """
    backend: Backend = "anthropic"
    base_url: Optional[str] = None      # only used for openai_compatible
    model: Optional[str] = None         # None → backend-specific default
    api_key: Optional[str] = None       # None → read from environment

    # ── Factory helpers ──────────────────────────────────────────────────────

    @classmethod
    def anthropic(cls, model: Optional[str] = None) -> "BackendConfig":
        return cls(
            backend="anthropic",
            model=model or "claude-haiku-4-5-20251001",
            api_key=os.environ.get("ANTHROPIC_API_KEY"),
        )

    @classmethod
    def anthropic_sonnet(cls) -> "BackendConfig":
        """Sonnet — use for ScientistAgent and high-stakes verification."""
        return cls(
            backend="anthropic",
            model="claude-sonnet-4-6",
            api_key=os.environ.get("ANTHROPIC_API_KEY"),
        )

    @classmethod
    def lm_studio(
        cls,
        model: Optional[str] = None,
        base_url: str = "http://localhost:1234/v1",
    ) -> "BackendConfig":
        """
        LM Studio serves whichever model you have loaded in the UI.
        The model name is technically ignored by LM Studio but must be
        a non-empty string for the OpenAI client.
        """
        return cls(
            backend="openai_compatible",
            base_url=base_url,
            model=model or "local-model",
            api_key="lm-studio",
        )

    @classmethod
    def ollama(
        cls,
        model: str = "llama3.1:8b",
        base_url: str = "http://localhost:11434/v1",
    ) -> "BackendConfig":
        """
        Ollama's OpenAI-compatible endpoint.
        `model` must match the name shown by `ollama list`.
        """
        return cls(
            backend="openai_compatible",
            base_url=base_url,
            model=model,
            api_key="ollama",
        )

    # ── Resolved defaults ────────────────────────────────────────────────────

    @property
    def resolved_model(self) -> str:
        if self.model:
            return self.model
        return "claude-haiku-4-5-20251001" if self.backend == "anthropic" else "local-model"

    @property
    def resolved_api_key(self) -> str:
        if self.api_key:
            return self.api_key
        if self.backend == "anthropic":
            return os.environ.get("ANTHROPIC_API_KEY", "")
        return "local"

    def __str__(self) -> str:
        if self.backend == "anthropic":
            return f"Anthropic({self.resolved_model})"
        return f"OpenAI-compatible({self.base_url}, model={self.resolved_model})"
