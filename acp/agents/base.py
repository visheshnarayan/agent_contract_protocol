"""
acp/agents/base.py

Abstract base class for both ACP agents.

Supports two LLM backends via BackendConfig:
  - "anthropic"         — Anthropic Claude API
  - "openai_compatible" — LM Studio, Ollama, or any OpenAI-compatible server

All LLM call logic is centralised in _call() so token counting, error
handling, and model selection are consistent across both agents.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING, Optional

from acp.backend import BackendConfig

if TYPE_CHECKING:
    from acp.logger import RunLogger


class BaseAgent(ABC):
    """
    Common interface and LLM plumbing for RequestingAgent and RespondingAgent.

    Subclasses implement the ACP-specific behaviour (contract proposal,
    interpretation, execution, verification) while this class handles the
    raw LLM calls and dispatches to the correct backend.
    """

    def __init__(
        self,
        name: str,
        backend: Optional[BackendConfig] = None,
        max_tokens: int = 2048,
        logger: Optional["RunLogger"] = None,
    ) -> None:
        self.name = name
        self.max_tokens = max_tokens
        self.backend = backend or BackendConfig.anthropic()
        self.logger = logger
        self._total_tokens: int = 0
        self._tokens_by_label: dict[str, int] = {}   # per-call-type breakdown
        self._current_session_id: Optional[str] = None  # set by ACPSession.run()
        self._client = self._build_client()

    # ── Client construction ──────────────────────────────────────────────────

    def _build_client(self):
        if self.backend.backend == "anthropic":
            import anthropic
            return anthropic.Anthropic(api_key=self.backend.resolved_api_key)
        else:
            # OpenAI-compatible: works for LM Studio and Ollama
            from openai import OpenAI
            return OpenAI(
                base_url=self.backend.base_url,
                api_key=self.backend.resolved_api_key,
            )

    # ── LLM call ─────────────────────────────────────────────────────────────

    def _call(
        self,
        system: str,
        messages: list[dict],
        temperature: float = 0.3,
        label: str = "",
    ) -> tuple[str, int]:
        """
        Make an LLM call and return (response_text, tokens_used).

        Dispatches to the correct backend.  The OpenAI-compatible path
        prepends the system prompt as a {"role": "system"} message, which
        is the format expected by LM Studio and Ollama.

        label — caller name for structured logging (e.g. "propose_contract").
        """
        if self.backend.backend == "anthropic":
            text, tokens = self._call_anthropic(system, messages, temperature)
        else:
            text, tokens = self._call_openai_compatible(system, messages, temperature)

        if label:
            self._tokens_by_label[label] = self._tokens_by_label.get(label, 0) + tokens

        if self.logger and label:
            self.logger.llm_call(
                agent_name=self.name,
                label=label,
                system=system,
                messages=messages,
                response=text,
                tokens=tokens,
                session_id=self._current_session_id,
            )

        return text, tokens

    def _call_anthropic(
        self,
        system: str,
        messages: list[dict],
        temperature: float,
    ) -> tuple[str, int]:
        try:
            response = self._client.messages.create(
                model=self.backend.resolved_model,
                max_tokens=self.max_tokens,
                temperature=temperature,
                system=system,
                messages=messages,
            )
        except Exception as e:
            # Surface API errors clearly rather than letting them silently
            # propagate as a generic ABORTED with 0 tokens.
            err_str = str(e)
            if "credit balance" in err_str or "billing" in err_str.lower():
                raise RuntimeError(
                    f"Anthropic API billing error — add credits at "
                    f"console.anthropic.com. Original: {e}"
                ) from e
            raise
        text = response.content[0].text
        tokens = response.usage.input_tokens + response.usage.output_tokens
        self._total_tokens += tokens
        return text, tokens

    def _call_openai_compatible(
        self,
        system: str,
        messages: list[dict],
        temperature: float,
    ) -> tuple[str, int]:
        # OpenAI chat format: system goes in as the first message
        chat_messages = [{"role": "system", "content": system}] + messages
        response = self._client.chat.completions.create(
            model=self.backend.resolved_model,
            max_tokens=self.max_tokens,
            temperature=temperature,
            messages=chat_messages,
        )
        text = response.choices[0].message.content or ""
        # Ollama / LM Studio may not always populate usage; fall back to 0
        usage = response.usage
        tokens = (usage.prompt_tokens + usage.completion_tokens) if usage else 0
        self._total_tokens += tokens
        return text, tokens

    # ── Shared properties ────────────────────────────────────────────────────

    @property
    def total_tokens(self) -> int:
        return self._total_tokens

    @property
    def model(self) -> str:
        return self.backend.resolved_model

    @abstractmethod
    def reset(self) -> None:
        """Reset agent state for a new session."""
        self._total_tokens = 0
        self._tokens_by_label = {}
        self._current_session_id = None
