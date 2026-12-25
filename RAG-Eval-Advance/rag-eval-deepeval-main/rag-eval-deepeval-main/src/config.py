"""Shared configuration for the RAG app and evaluation scripts."""

import os
from pathlib import Path

from dotenv import load_dotenv


def _find_env_file() -> Path | None:
    """Find the workspace-level .env.local without depending on the CWD."""
    for directory in Path(__file__).resolve().parents:
        candidate = directory / ".env.local"
        if candidate.is_file():
            return candidate
    return None


def load_project_environment() -> Path | None:
    """Load .env.local and preserve compatibility with the existing env names."""
    env_file = _find_env_file()
    if env_file:
        load_dotenv(env_file)

    # The RAG app uses the requested LOCAL_OLLAMA_* names. These aliases let
    # the existing workspace configuration continue to work while it migrates.
    aliases = {
        "LOCAL_OLLAMA_BASE_URL": "LOCAL_MODEL_BASE_URL",
        "LOCAL_OLLAMA_MODEL": "OLLAMA_MODEL_NAME",
    }
    for target, legacy in aliases.items():
        if not os.getenv(target) and os.getenv(legacy):
            os.environ[target] = os.environ[legacy]

    return env_file


def require_local_ollama_settings() -> tuple[str, str]:
    """Return the local generator settings with a clear startup error if absent."""
    base_url = os.getenv("LOCAL_OLLAMA_BASE_URL")
    model = os.getenv("LOCAL_OLLAMA_MODEL")
    missing = [
        name
        for name, value in {
            "LOCAL_OLLAMA_BASE_URL": base_url,
            "LOCAL_OLLAMA_MODEL": model,
        }.items()
        if not value
    ]
    if missing:
        raise RuntimeError(
            "Missing local Ollama configuration: "
            + ", ".join(missing)
            + ". Set these in .env.local."
        )
    return base_url, model


load_project_environment()
