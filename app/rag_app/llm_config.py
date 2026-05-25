from __future__ import annotations

import json
import os
import shutil
from dataclasses import dataclass
from pathlib import Path


APP_DIR = Path(__file__).resolve().parents[1]
CONFIG_PATH = APP_DIR / "llm_config.json"
DEFAULT_BASE_URL = "http://127.0.0.1:8080"


@dataclass(frozen=True)
class LLMConfig:
    base_url: str = DEFAULT_BASE_URL
    server_exe: Path | None = None
    model_path: Path | None = None


def load_llm_config() -> LLMConfig:
    data: dict[str, str] = {}
    if CONFIG_PATH.exists():
        try:
            data = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            data = {}

    base_url = os.environ.get("LLAMA_CPP_BASE_URL") or data.get("base_url") or DEFAULT_BASE_URL
    server_exe = _path_from_value(os.environ.get("LLAMA_SERVER_EXE") or data.get("server_exe"))
    model_path = _path_from_value(os.environ.get("LLAMA_MODEL_PATH") or data.get("model_path"))

    return LLMConfig(
        base_url=base_url.rstrip("/"),
        server_exe=server_exe,
        model_path=model_path,
    )


def save_llm_config(config: LLMConfig) -> None:
    payload = {
        "base_url": config.base_url,
        "server_exe": _portable_path_value(config.server_exe),
        "model_path": _portable_path_value(config.model_path),
    }
    CONFIG_PATH.write_text(json.dumps(payload, indent=2), encoding="utf-8")


def discover_llama_server() -> Path | None:
    config = load_llm_config()
    candidates = [
        config.server_exe,
        APP_DIR / "llama-server.exe",
        APP_DIR / "llama.cpp" / "llama-server.exe",
        APP_DIR / "llama-server",
        APP_DIR / "llama.cpp" / "llama-server",
    ]
    path_candidate = shutil.which("llama-server") or shutil.which("llama-server.exe")
    if path_candidate:
        candidates.append(Path(path_candidate))

    for candidate in candidates:
        if candidate and candidate.exists():
            return candidate
    return None


def discover_model_path() -> Path | None:
    config = load_llm_config()
    if config.model_path and config.model_path.exists():
        return config.model_path

    models_dir = APP_DIR / "models"
    models_dir.mkdir(exist_ok=True)
    models = sorted(models_dir.glob("*.gguf"))
    return models[0] if models else None


def _path_from_value(value: str | None) -> Path | None:
    if not value:
        return None
    path = Path(value).expanduser()
    if not path.is_absolute():
        path = APP_DIR / path
    return path if path.exists() else None


def _portable_path_value(path: Path | None) -> str:
    if not path:
        return ""
    try:
        return str(path.resolve().relative_to(APP_DIR))
    except ValueError:
        return str(path)
