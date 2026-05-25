Proposed portable solution

We will build a portable local Retrieval-Augmented Generation (RAG) application that can be shared as a project folder and run without dependence on an employer-specific cloud environment. The application will ingest approved Word and PDF documents, split them into searchable chunks, store the chunks and embeddings in a local vector database, and provide a simple chat interface so a user can ask questions in natural language and receive grounded answers from the source documents.

Proposed technical stack

- llama.cpp
  Local inference runtime for running GGUF language models on CPU or GPU. It will be used for the chat model and, where suitable, the embedding model through its local API/server.

- GGUF model files
  Downloaded model weights in GGUF format, stored locally and loaded by llama.cpp. One model can be used for chat, and a separate embedding-capable model can be used for document and query embeddings if needed.

- Python
  Main application language used to orchestrate ingestion, retrieval, prompting, and the user interface.

- Gradio
  Lightweight web interface for the chat application. This will provide the prompt box, conversation window, and optional source reference display.

- Chroma
  Local persistent vector database used to store document chunks, metadata, and embeddings on disk so the knowledge base can be reused without re-indexing every time.

- pypdf
  Used to extract text from PDF documents.

- python-docx
  Used to read Word documents in .docx format.

What we want to build

The aim is to build a simple internal knowledge assistant that improves how users search and use documentation. Instead of manually opening multiple files and searching through runbooks, guides, onboarding notes, or process documents, the user will ask a question through the chat interface. The application will retrieve the most relevant document chunks from the local vector store and send them to the local chat model, which will generate a grounded answer based on those retrieved sections. The response should include source references so the user can verify where the answer came from.

High-level workflow

1. Place approved PDF and Word documents into a local documents folder.
2. Run an ingestion script to extract text, split documents into chunks, and generate embeddings.
3. Store chunks, metadata, and embeddings in a local Chroma database.
4. Start the llama.cpp local server with the selected GGUF model or models.
5. Run the Gradio application.
6. User asks a question in the chat interface.
7. The application embeds the query, retrieves the most relevant chunks from Chroma, and sends them with the prompt to the local chat model.
8. The model returns a grounded answer, and the interface displays the answer with source references.

Platform-agnostic constraints

- The solution must remain portable and should not depend on employer-specific Azure or cloud infrastructure.
- The chosen model must fit the available hardware, especially RAM and GPU/CPU capability.
- A smaller quantised model may be needed to keep performance acceptable on a standard workstation.
- PDF quality matters. Digitally generated PDFs are easier to extract text from than scanned image-only PDFs.
- The first version should keep the document set small and controlled to reduce indexing time and improve answer quality.
- The application should return source references to reduce the risk of unsupported answers.
- Sensitive documents should only be used if they are approved for local processing and storage.
- The build should stay simple: local files, local vector store, local model runtime, and a lightweight Python UI.