from __future__ import annotations

from pathlib import Path

from rag_app.llm_config import DEFAULT_BASE_URL, LLMConfig, discover_llama_server, discover_model_path, save_llm_config


def main() -> None:
    print("Configure Local LLM for Full RAG Mode")
    print("=====================================")
    print("This project needs a local llama.cpp server executable and a GGUF model file.")
    print("After this setup, start_app.bat can start the model server and the chat app together.")
    print()

    server = discover_llama_server()
    if server:
        print(f"Found llama.cpp server: {server}")
    else:
        server = _ask_existing_path("Paste the full path to llama-server.exe")

    model = discover_model_path()
    if model:
        print(f"Found GGUF model: {model}")
    else:
        model = _ask_existing_path("Paste the full path to your .gguf model file")

    base_url = input(f"llama.cpp server URL [{DEFAULT_BASE_URL}]: ").strip() or DEFAULT_BASE_URL
    save_llm_config(LLMConfig(base_url=base_url.rstrip("/"), server_exe=server, model_path=model))
    print()
    print("Saved LLM configuration.")
    print("Next step: double-click start_app.bat")


def _ask_existing_path(prompt: str) -> Path | None:
    while True:
        value = input(f"{prompt}, or press Enter to skip: ").strip().strip('"')
        if not value:
            return None
        path = Path(value)
        if path.exists():
            return path
        print("That path does not exist. Please try again.")


if __name__ == "__main__":
    main()
