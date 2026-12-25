"""Evaluation package setup."""

# Run before any individual eval module so DeepEval can see OPENAI_API_KEY,
# even when the command is launched from the project directory.
from src.config import load_project_environment

load_project_environment()
