"""
tests/conftest.py

Pytest configuration — registers --backend, --model, --base-url CLI flags
so integration tests can switch backends without code changes.
"""


def pytest_addoption(parser):
    parser.addoption(
        "--backend",
        default="anthropic",
        choices=["anthropic", "ollama", "lm_studio", "openai_compatible"],
        help="LLM backend for integration tests",
    )
    parser.addoption(
        "--model",
        default=None,
        help="Model name (e.g. llama3.1:8b for Ollama)",
    )
    parser.addoption(
        "--base-url",
        default=None,
        help="Override base URL for local backends",
    )
