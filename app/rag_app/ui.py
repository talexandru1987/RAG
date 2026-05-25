from __future__ import annotations

import os
import threading
from collections.abc import Callable

from .config import GRADIO_HOST, GRADIO_INBROWSER, GRADIO_PORT
from .initializer import initialize_knowledge_base
from .llm_config import CONFIG_PATH, discover_llama_server, discover_model_path
from .qa import RAGAssistant
from .shutdown import stop_local_llama_servers


FUTURISTIC_CSS = """
:root {
  --sb-bg: #070b12;
  --sb-panel: rgba(13, 20, 32, 0.88);
  --sb-panel-2: rgba(20, 30, 47, 0.9);
  --sb-line: rgba(121, 214, 255, 0.22);
  --sb-line-strong: rgba(121, 214, 255, 0.42);
  --sb-text: #e8f6ff;
  --sb-muted: #8ba3b8;
  --sb-cyan: #5dd8ff;
  --sb-green: #6dffb5;
}

body, .gradio-container {
  min-height: 100vh;
  background:
    linear-gradient(120deg, rgba(16, 34, 58, 0.95), rgba(7, 11, 18, 0.98) 45%, rgba(8, 18, 24, 0.98)),
    repeating-linear-gradient(90deg, rgba(93, 216, 255, 0.045) 0 1px, transparent 1px 64px),
    repeating-linear-gradient(0deg, rgba(93, 216, 255, 0.032) 0 1px, transparent 1px 64px) !important;
  color: var(--sb-text) !important;
  font-family: Inter, Segoe UI, Arial, sans-serif !important;
}

.sb-shell {
  max-width: 1180px;
  margin: 0 auto;
  padding: 22px 18px 14px;
}

.sb-header {
  border: 1px solid var(--sb-line);
  background: linear-gradient(180deg, rgba(16, 29, 45, 0.92), rgba(10, 16, 26, 0.72));
  box-shadow: 0 18px 55px rgba(0, 0, 0, 0.35), inset 0 1px 0 rgba(255, 255, 255, 0.06);
  border-radius: 14px;
  padding: 20px 22px;
  margin-bottom: 16px;
}

.sb-kicker {
  color: var(--sb-cyan);
  font-size: 12px;
  letter-spacing: 0.22em;
  text-transform: uppercase;
  margin-bottom: 8px;
}

.sb-title {
  font-size: clamp(28px, 4vw, 48px);
  line-height: 1;
  font-weight: 750;
  letter-spacing: 0;
  margin: 0;
}

.sb-description {
  color: var(--sb-muted);
  font-size: 14px;
  line-height: 1.5;
  max-width: 880px;
  margin-top: 12px;
}

.sb-status {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  color: var(--sb-green);
  border: 1px solid rgba(109, 255, 181, 0.32);
  background: rgba(109, 255, 181, 0.08);
  border-radius: 999px;
  padding: 7px 11px;
  margin-top: 14px;
  font-size: 12px;
}

.sb-status.offline {
  color: #ffd36d;
  border-color: rgba(255, 211, 109, 0.32);
  background: rgba(255, 211, 109, 0.08);
}

.sb-chat-panel {
  border: 1px solid var(--sb-line) !important;
  background: var(--sb-panel) !important;
  border-radius: 14px !important;
  box-shadow: 0 18px 55px rgba(0, 0, 0, 0.32) !important;
  overflow: hidden;
}

.sb-init-panel {
  border: 1px solid var(--sb-line);
  background: rgba(9, 15, 24, 0.72);
  border-radius: 14px;
  padding: 14px;
  margin-bottom: 14px;
}

.sb-init-title {
  color: var(--sb-text);
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  margin-bottom: 8px;
}

.sb-init-copy {
  color: var(--sb-muted);
  font-size: 12px;
  line-height: 1.4;
  margin-bottom: 10px;
}

.sb-init-warning {
  color: #ffd36d;
  font-size: 11px;
  line-height: 1.4;
  border: 1px solid rgba(255, 211, 109, 0.24);
  background: rgba(255, 211, 109, 0.07);
  border-radius: 10px;
  padding: 9px 10px;
  margin-bottom: 10px;
}

#folder-path textarea,
#folder-picker {
  background: rgba(6, 11, 18, 0.85) !important;
  border-color: var(--sb-line) !important;
  border-radius: 12px !important;
}

#init-button {
  border-radius: 12px !important;
  border: 1px solid rgba(109, 255, 181, 0.38) !important;
  background: linear-gradient(180deg, rgba(109, 255, 181, 0.22), rgba(38, 120, 91, 0.2)) !important;
  color: var(--sb-text) !important;
  font-weight: 700 !important;
}

#init-status {
  color: var(--sb-muted) !important;
  font-size: 12px !important;
}

#rag-chat {
  background: transparent !important;
  min-height: 58vh;
}

#rag-chat .message {
  border-radius: 12px !important;
  border: 1px solid rgba(255, 255, 255, 0.07) !important;
  box-shadow: none !important;
  font-size: 15px !important;
  line-height: 1.55 !important;
}

#rag-chat .message.user {
  background: linear-gradient(180deg, rgba(83, 120, 255, 0.22), rgba(60, 78, 129, 0.22)) !important;
  border-color: rgba(123, 151, 255, 0.32) !important;
}

#rag-chat .message.bot {
  background: linear-gradient(180deg, rgba(14, 27, 43, 0.96), rgba(9, 17, 28, 0.92)) !important;
  border-color: var(--sb-line-strong) !important;
}

.sb-input-row {
  display: grid;
  grid-template-columns: minmax(0, 1fr) auto;
  gap: 10px;
  margin-top: 12px;
}

#rag-input textarea {
  background: rgba(6, 11, 18, 0.95) !important;
  border: 1px solid var(--sb-line-strong) !important;
  color: var(--sb-text) !important;
  border-radius: 12px !important;
  min-height: 54px !important;
}

#rag-submit {
  height: 54px;
  min-width: 118px;
  border-radius: 12px !important;
  border: 1px solid rgba(93, 216, 255, 0.45) !important;
  background: linear-gradient(180deg, rgba(93, 216, 255, 0.28), rgba(39, 84, 130, 0.34)) !important;
  color: var(--sb-text) !important;
  font-weight: 700 !important;
}

#rag-clear {
  border-radius: 10px !important;
  border: 1px solid rgba(255, 255, 255, 0.12) !important;
  background: rgba(255, 255, 255, 0.04) !important;
  color: var(--sb-muted) !important;
}

.sb-footer-row {
  align-items: center;
  justify-content: space-between;
  gap: 14px;
  margin-top: 10px;
}

.sb-close-html {
  max-width: 150px;
  min-height: 40px;
  padding: 8px 14px;
  border-radius: 10px !important;
  border: 1px solid rgba(255, 111, 145, 0.42) !important;
  background: linear-gradient(180deg, rgba(255, 111, 145, 0.18), rgba(92, 30, 51, 0.28)) !important;
  color: #ffe6ed !important;
  font-weight: 700 !important;
  cursor: pointer;
}

.sb-close-html:hover {
  border-color: rgba(255, 111, 145, 0.72) !important;
}

#hidden-close-app {
  display: none !important;
}

#close-status {
  color: #ffd36d !important;
  font-size: 12px !important;
}

.sb-footer {
  color: rgba(232, 246, 255, 0.48);
  font-size: 11px;
  text-align: right;
  margin-top: 10px;
  letter-spacing: 0.08em;
}
"""


def launch_ui(on_shutdown: Callable[[], None] | None = None) -> None:
    assistant = RAGAssistant()
    llm_available = assistant.llama.is_available()
    description = _description(llm_available)
    try:
        import gradio as gr
    except Exception:
        _launch_console_fallback(assistant)
        return

    def respond(message: str, history):
        current_history = list(history or [])
        message = (message or "").strip()
        if not message:
            return current_history, current_history, ""

        answer = assistant.answer(message, history=current_history)
        current_history.append({"role": "user", "content": message})
        current_history.append({"role": "assistant", "content": answer.text})
        return current_history, current_history, ""

    def initialize_documents(selected_files, source_folder):
        try:
            result = initialize_knowledge_base(selected_files=selected_files, source_folder=source_folder)
        except Exception as exc:
            return f"Initialization failed: {exc}"

        if result.document_count == 0:
            return (
                "Warning: no PDF or .docx documents were found. "
                "All previous indexed chunks were wiped, no document data was processed, "
                "and the knowledge base is now empty."
            )
        return (
            f"Knowledge base initialized: {result.document_count} document(s), "
            f"{result.chunk_count} searchable chunk(s)."
        )

    def clear_chat():
        return [], [], ""

    def close_application():
        def shutdown() -> None:
            try:
                if on_shutdown:
                    on_shutdown()
                else:
                    stop_local_llama_servers()
            finally:
                os._exit(0)

        threading.Timer(1.0, shutdown).start()
        return "Closing SolarBite RAG and stopping the local LLM server. This browser tab can be closed."

    with gr.Blocks(title="Local RAG Knowledge Assistant") as interface:
        with gr.Column(elem_classes=["sb-shell"]):
            gr.HTML(_header_html(llm_available, description))
            with gr.Column(elem_classes=["sb-init-panel"]):
                gr.HTML(
                    "<div class='sb-init-title'>Knowledge base initialization</div>"
                    "<div class='sb-init-copy'>Select a folder of approved PDFs and Word documents, then initialize. "
                    "This wipes the old indexed chunks and rebuilds the knowledge base from the selected folder. "
                    "If no folder is selected, the app rebuilds from the current documents folder.</div>"
                    "<div class='sb-init-warning'>Initialize always discards the currently processed document data first. "
                    "If no PDF or .docx documents are present, the knowledge base remains empty and the chat will warn that it has no documents to search.</div>"
                )
                folder_picker = gr.File(
                    label="Select document folder",
                    file_count="directory",
                    file_types=[".pdf", ".docx"],
                    type="filepath",
                    elem_id="folder-picker",
                )
                folder_path = gr.Textbox(
                    label="Optional folder path on this computer",
                    placeholder="Example: C:\\Users\\Alexandru\\Documents\\Approved Docs",
                    lines=1,
                    elem_id="folder-path",
                )
                init_button = gr.Button("Initialize / Re-index Documents", elem_id="init-button")
                init_status = gr.Markdown("", elem_id="init-status")
            chatbot = gr.Chatbot(
                value=[],
                show_label=False,
                height=620,
                elem_id="rag-chat",
                elem_classes=["sb-chat-panel"],
            )
            history_state = gr.State([])
            with gr.Row(elem_classes=["sb-input-row"]):
                textbox = gr.Textbox(
                    placeholder="Ask about your indexed documents...",
                    show_label=False,
                    lines=1,
                    max_lines=4,
                    elem_id="rag-input",
                )
                submit = gr.Button("Ask", elem_id="rag-submit")
            clear = gr.Button("Clear conversation", elem_id="rag-clear")
            with gr.Row(elem_classes=["sb-footer-row"]):
                gr.HTML(
                    "<button class='sb-close-html' type='button' "
                    "onclick=\"if (confirm('Close SolarBite RAG? This will stop the chat app and the local LLM server.')) "
                    "{ const target = document.querySelector('#hidden-close-app button'); if (target) target.click(); }\">"
                    "Close App</button>"
                )
                gr.HTML("<div class='sb-footer'>Produced by SolarBite</div>")
            close_button = gr.Button("Close App", elem_id="hidden-close-app")
            close_status = gr.Markdown("", elem_id="close-status")

        textbox.submit(respond, inputs=[textbox, history_state], outputs=[chatbot, history_state, textbox])
        submit.click(respond, inputs=[textbox, history_state], outputs=[chatbot, history_state, textbox])
        clear.click(clear_chat, inputs=None, outputs=[chatbot, history_state, textbox])
        init_button.click(initialize_documents, inputs=[folder_picker, folder_path], outputs=[init_status])
        close_button.click(
            close_application,
            inputs=None,
            outputs=[close_status],
            api_visibility="private",
        )

    interface.launch(server_name=GRADIO_HOST, server_port=GRADIO_PORT, inbrowser=GRADIO_INBROWSER, css=FUTURISTIC_CSS)


def _launch_console_fallback(assistant: RAGAssistant) -> None:
    print("Gradio is not installed. Running a local console chat fallback.")
    print("Install requirements.txt to use the web interface.")
    while True:
        try:
            question = input("Question: ").strip()
        except EOFError:
            break
        if question.lower() in {"quit", "exit"}:
            break
        answer = assistant.answer(question)
        print(answer.text)


def _description(llm_available: bool) -> str:
    if llm_available:
        return "Full RAG mode active. Retrieved document context is being sent to the local llama.cpp model."

    server = discover_llama_server()
    model = discover_model_path()
    missing = []
    if not server:
        missing.append("llama-server")
    if not model:
        missing.append("a .gguf model")
    detail = ", ".join(missing) if missing else "a running llama.cpp server"
    return (
        "LLM server is not connected. The chat can show grounded document evidence, but full RAG answers need "
        f"{detail}. Run setup_llm.bat once, then start_app.bat. Config file: {CONFIG_PATH}"
    )


def _header_html(llm_available: bool, description: str) -> str:
    status_class = "sb-status" if llm_available else "sb-status offline"
    status_text = "LOCAL LLM CONNECTED" if llm_available else "LLM SETUP REQUIRED"
    return f"""
    <div class="sb-header">
      <div class="sb-kicker">On-premises RAG system</div>
      <h1 class="sb-title">Local Knowledge Assistant</h1>
      <div class="sb-description">{description}</div>
      <div class="{status_class}">{status_text}</div>
    </div>
    """
