# Build Portable Local RAG Knowledge Assistant

## Description / Context
Build a portable local Retrieval-Augmented Generation application for approved PDF and Word documentation. The application ingests local documents, indexes searchable chunks in Chroma, and gives users a Gradio chat surface that answers natural-language questions from retrieved source content.

All core processing runs locally with Python, llama.cpp, GGUF model files, Chroma, pypdf, python-docx, and Gradio. The solution uses local files, a local vector store, a local model runtime, and a lightweight Python UI without employer-specific Azure infrastructure, cloud infrastructure, hosted model APIs, remote document fetching, and live dataset downloads.

The first version targets a controlled local document set with extractable text and returns answers with source references.

## Tech Stack
- Frontend: Gradio
- Backend: Python, llama.cpp local API/server, GGUF model files, pypdf, python-docx
- Database: Chroma local persistent vector database
- Styling: Gradio component defaults
- Runtime: Python and llama.cpp local server
- Constraints: Local execution with approved local documents, local model files, local vector storage, and no cloud dependency.

## Key Requirements

### Core Workflows
- Create a portable local RAG application.
- Use `documents/` as the local documents folder.
- Accept approved PDF files from `documents/`.
- Accept approved .docx files from `documents/`.
- Provide `python ingest.py` as the ingestion command.
- Extract text from PDF documents with pypdf.
- Extract text from .docx documents with python-docx.
- Split extracted text into searchable chunks.
- Generate embeddings for indexed chunks.
- Store chunks in Chroma.
- Store metadata in Chroma.
- Store embeddings in Chroma.
- Persist the Chroma database on disk at `chroma_db/`.
- Start llama.cpp with local GGUF model files for chat inference.
- Start the Gradio application with `python app.py`.
- Accept natural-language questions through the Gradio chat interface.
- Embed each user question.
- Retrieve relevant chunks from Chroma for each user question.
- Send retrieved chunks and the user question to the local chat model.
- Display a grounded answer based on retrieved source document chunks.
- Display source references with each answer.

### Data and Business Rules
- Ingest only approved documents from `documents/`.
- Support PDF documents with extractable text.
- Support Word documents in .docx format.
- Exclude unapproved sensitive documents from local processing and local storage.
- Reuse the persisted Chroma database between application runs.
- Do not require re-indexing before every chat session.
- Ground answers in retrieved sections from indexed documents.
- Include source references that identify the document source behind answer content.
- Keep the first document set controlled in size and content.
- Treat scanned image-only PDFs as outside baseline PDF extraction.
- Do not require OCR for the baseline PDF ingestion path.

### UI and Usability
- Use Gradio as the web interface.
- Provide a prompt box for natural-language questions.
- Provide a conversation display for chat responses.
- Show source references in the chat output.
- Keep the interface simple and functional.

### Constraints
- Keep all application data local.
- Keep all model files local.
- Use local llama.cpp inference with GGUF model files.
- Select GGUF model files that fit the target workstation memory and compute capacity.
- Use Chroma as the persistent local vector database.
- Do not depend on employer-specific Azure infrastructure.
- Do not depend on cloud infrastructure.
- Do not call hosted chat model APIs.
- Do not call hosted embedding APIs.
- Do not fetch documents from remote sources.
- Do not download live datasets during application use.
- Keep the implementation simple: local files, local vector store, local model runtime, and lightweight Python UI.

## Expected Interface
### local documents folder
- **Path:** `documents/`
- **Name:** local documents folder
- **Type:** file
- **Input:** Approved `.pdf` files and approved `.docx` files.
- **Output:** Local files available to the ingestion command.
- **Description:** User-facing folder that holds approved source documents before indexing.

### `python ingest.py`
- **Path:** `ingest.py`
- **Name:** `python ingest.py`
- **Type:** CLI command
- **Input:** Approved `.pdf` files and approved `.docx` files in `documents/`.
- **Output:** Persistent Chroma database at `chroma_db/` containing chunks, metadata, and embeddings.
- **Description:** Extracts text, chunks content, generates embeddings, and writes indexed records to Chroma.

### local Chroma database
- **Path:** `chroma_db/`
- **Name:** local Chroma database
- **Type:** file
- **Input:** Document chunks, metadata, and embeddings.
- **Output:** Persisted vector database reused by the chat application.
- **Description:** Stores the local indexed knowledge base on disk.

### `python app.py`
- **Path:** `app.py`
- **Name:** `python app.py`
- **Type:** CLI command
- **Input:** Local Chroma database at `chroma_db/`, local llama.cpp server, and local GGUF model files.
- **Output:** Running Gradio chat application.
- **Description:** Starts the web interface used to ask questions and receive grounded answers.

### Gradio chat interface
- **Path:** `app.py`
- **Name:** Gradio chat interface
- **Type:** service
- **Input:** `question: str`
- **Output:** `str` answer text plus `list[str]` source references.
- **Description:** Accepts a natural-language question, retrieves relevant chunks, sends context to the local chat model, and displays a grounded answer with source references.

### answer with source references
- **Path:** `app.py`
- **Name:** answer with source references
- **Type:** interface
- **Input:** `question: str` and retrieved document chunks as `list[str]`.
- **Output:** `str` answer text plus `list[str]` source references.
- **Description:** Returns user-visible answer text with references to source documents used for answer generation.

## Current State
- Empty repository with test files only.
