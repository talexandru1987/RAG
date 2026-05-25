from __future__ import annotations

import os
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

from rag_app.llm_config import (
    LLMConfig,
    discover_llama_server,
    discover_model_path,
    load_llm_config,
    save_llm_config,
)
from rag_app.shutdown import stop_local_llama_servers, stop_process_tree

APP_DIR = Path(__file__).resolve().parent
DEFAULT_BASE_URL = "http://127.0.0.1:8080"
DEFAULT_PORT = "8080"


def main() -> None:
    os.chdir(APP_DIR)
    sys.path.insert(0, str(APP_DIR))
    documents_dir = APP_DIR / "documents"
    documents_dir.mkdir(exist_ok=True)

    print("Local RAG Knowledge Assistant")
    print("=============================")
    print(f"Documents folder: {documents_dir}")
    print("Put approved PDF and .docx files in that folder, then run ingestion from the menu below.")
    print()

    if _ask_yes_no("Run document ingestion now", default=True):
        _run_checked([sys.executable, "ingest.py"], "Document ingestion failed")

    server_process = None
    config = load_llm_config()
    base_url = config.base_url or DEFAULT_BASE_URL
    if _server_reachable(base_url):
        print(f"Found llama.cpp server at {base_url}")
    else:
        server_process = _start_llama_server(base_url)

    print()
    print("Opening the chat window at http://127.0.0.1:7860")
    print("Close this window to stop the app.")
    print()

    def shutdown_everything() -> None:
        stop_process_tree(server_process)
        stop_local_llama_servers()

    try:
        from rag_app.ui import launch_ui

        launch_ui(on_shutdown=shutdown_everything)
    finally:
        shutdown_everything()


def _ask_yes_no(prompt: str, default: bool) -> bool:
    suffix = "Y/n" if default else "y/N"
    answer = input(f"{prompt}? [{suffix}] ").strip().lower()
    if not answer:
        return default
    return answer in {"y", "yes"}


def _run_checked(command: list[str], failure_message: str) -> None:
    result = subprocess.run(command, cwd=APP_DIR)
    if result.returncode != 0:
        raise SystemExit(f"{failure_message}. Exit code: {result.returncode}")


def _server_reachable(base_url: str) -> bool:
    try:
        with urllib.request.urlopen(f"{base_url}/v1/models", timeout=2):
            return True
    except Exception:
        return False


def _start_llama_server(base_url: str) -> subprocess.Popen | None:
    server_exe = discover_llama_server()
    model_path = discover_model_path()

    if not server_exe:
        print("FULL RAG MODE IS NOT READY: llama.cpp server was not found.")
        print("Run setup_llm.bat once, or place llama-server.exe in this app folder.")
        print("The chat will open in retrieval-only evidence mode until the LLM is configured.")
        return None

    if not model_path:
        print("FULL RAG MODE IS NOT READY: no GGUF model file was found.")
        print(f"Place a .gguf file in {APP_DIR / 'models'} or run setup_llm.bat.")
        print("The chat will open in retrieval-only evidence mode until the LLM is configured.")
        return None

    save_llm_config(LLMConfig(base_url=base_url, server_exe=server_exe, model_path=model_path))

    port = _port_from_base_url(base_url)
    command = [str(server_exe), "-m", str(model_path), "--host", "127.0.0.1", "--port", port]
    print(f"Starting llama.cpp server with model: {model_path}")
    process = subprocess.Popen(command, cwd=APP_DIR)

    for _ in range(60):
        if process.poll() is not None:
            print("llama.cpp server stopped before it became reachable.")
            return None
        if _server_reachable(base_url):
            print(f"llama.cpp server is ready at {base_url}")
            return process
        time.sleep(1)

    print("llama.cpp server did not become reachable within 60 seconds.")
    return process


def _port_from_base_url(base_url: str) -> str:
    if ":" not in base_url.rsplit("/", 1)[-1]:
        return DEFAULT_PORT
    return base_url.rsplit(":", 1)[-1].split("/", 1)[0] or DEFAULT_PORT


if __name__ == "__main__":
    main()
