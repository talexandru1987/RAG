from __future__ import annotations

import json
import urllib.error
import urllib.request

from .llm_config import load_llm_config


class LlamaCppClient:
    def __init__(self) -> None:
        config = load_llm_config()
        self.base_url = config.base_url.rstrip("/")
        self.model = "local-gguf"
        self.timeout = 20.0

    def is_available(self) -> bool:
        try:
            with urllib.request.urlopen(f"{self.base_url}/v1/models", timeout=2):
                return True
        except Exception:
            return False

    def generate(self, question: str, context: str, history=None) -> str | None:
        messages = [
            {
                "role": "system",
                "content": (
                    "You are a local RAG assistant. Answer naturally using only the supplied source context. "
                    "When the answer is not in the context, say that the indexed documents do not contain it. "
                    "Keep answers concise. Do not append source lists, citations, or chunk identifiers unless the user explicitly asks for sources."
                ),
            },
        ]
        messages.extend(_history_to_messages(history))
        messages.append(
            {
                "role": "user",
                "content": f"Source context:\n{context}\n\nQuestion: {question}",
            }
        )
        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": 0.2,
        }
        data = json.dumps(payload).encode("utf-8")
        request = urllib.request.Request(
            f"{self.base_url}/v1/chat/completions",
            data=data,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                body = json.loads(response.read().decode("utf-8"))
        except (OSError, urllib.error.URLError, TimeoutError, json.JSONDecodeError):
            return None

        choices = body.get("choices") or []
        if not choices:
            return None
        message = choices[0].get("message") or {}
        content = message.get("content")
        return content.strip() if isinstance(content, str) and content.strip() else None


def _history_to_messages(history) -> list[dict[str, str]]:
    if not history:
        return []
    messages: list[dict[str, str]] = []
    for item in list(history)[-6:]:
        if isinstance(item, dict):
            role = item.get("role")
            content = item.get("content")
            if role in {"user", "assistant"} and isinstance(content, str) and content.strip():
                messages.append({"role": role, "content": content.strip()})
        elif isinstance(item, (list, tuple)) and len(item) >= 2:
            user_text, assistant_text = item[0], item[1]
            if isinstance(user_text, str) and user_text.strip():
                messages.append({"role": "user", "content": user_text.strip()})
            if isinstance(assistant_text, str) and assistant_text.strip():
                messages.append({"role": "assistant", "content": assistant_text.strip()})
    return messages
