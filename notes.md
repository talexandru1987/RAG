# Task Notes

- Build a portable local RAG app, not a cloud-backed or employer-specific solution.
- Keep all core data local: documents folder, Chroma vector store, GGUF model files, and llama.cpp runtime.
- Do not depend on Azure, employer infrastructure, hosted LLM APIs, external embedding APIs, CDNs, or live document fetching.
- Required document inputs from the seed are approved `.pdf` and `.docx` files.
- Use `pypdf` for PDF text extraction and `python-docx` for Word document reading.
- Use Chroma as the local persistent vector database for chunks, embeddings, and metadata.
- Use Gradio for the chat UI.
- Use llama.cpp with local GGUF model files for chat inference, and for embeddings where suitable.
- Support a small, controlled document set for the first version.
- Include source references with answers so users can verify retrieved evidence.
- Treat scanned/image-only PDFs as a limitation unless OCR is explicitly added.
- Keep the implementation simple: local files, local vector store, local model runtime, lightweight Python UI.
- Do not store or process sensitive documents unless they are approved for local processing and storage.