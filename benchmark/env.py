"""Read required settings from environment variables (no defaults for secrets)."""
import os


def require_env(name: str) -> str:
    value = os.environ.get(name)
    if not value:
        raise RuntimeError(
            f"Environment variable {name} is not set. "
            "Copy .env.example to .env, fill it in, and export it (see README 'Setup')."
        )
    return value
