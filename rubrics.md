1. [Dimension: instruction_following] [Weight: 5] The solution uses Python as the main application language for ingestion, retrieval, prompting, and the user interface.
2. [Dimension: instruction_following] [Weight: 5] The solution uses llama.cpp with local GGUF model files for chat inference.
3. [Dimension: instruction_following] [Weight: 5] The solution uses Gradio as the user-facing web interface.
4. [Dimension: instruction_following] [Weight: 5] The solution uses Chroma as the persistent local vector database for chunks, metadata, and embeddings.
5. [Dimension: instruction_following] [Weight: 5] The solution uses pypdf for extracting text from extractable-text PDF documents.
6. [Dimension: instruction_following] [Weight: 5] The solution uses python-docx for reading .docx Word documents.
7. [Dimension: instruction_following] [Weight: 5] The solution keeps documents, vector data, model files, inference, retrieval, and chat processing local to the project environment.
8. [Dimension: instruction_following] [Weight: 5] The solution excludes employer-specific Azure services, cloud infrastructure, hosted chat APIs, hosted embedding APIs, remote document fetching, and live dataset downloads.
9. [Dimension: instruction_following] [Weight: 5] The solution provides `python app.py` as the public command that starts the Gradio chat application.
10. [Dimension: code_correctness] [Weight: 5] The Gradio interface provides a prompt box that accepts natural-language user questions.
11. [Dimension: code_correctness] [Weight: 5] The Gradio interface displays conversation responses generated from retrieved indexed source chunks.
12. [Dimension: code_correctness] [Weight: 5] Each user-visible answer includes source references that identify the source document evidence used for generation.
13. [Dimension: code_correctness] [Weight: 5] The chat workflow embeds each user question, retrieves relevant chunks from Chroma, and sends the retrieved context with the question to the local chat model.
14. [Dimension: code_correctness] [Weight: 5] The application reuses the persisted Chroma knowledge base across chat sessions without requiring document ingestion before every session.
15. [Dimension: instruction_following] [Weight: 3] The first-version workflow supports a controlled local document set with extractable-text PDFs and .docx files.
16. [Dimension: code_quality] [Weight: 3] The implementation separates ingestion, retrieval, model communication, and UI concerns into maintainable Python code.
17. [Dimension: code_quality] [Weight: 3] The implementation uses local project paths or user-provided configuration for documents, Chroma storage, model files, and llama.cpp server access.
18. [Dimension: code_clarity] [Weight: 3] The code names and organizes ingestion, retrieval, prompting, and UI logic so the local RAG workflow is understandable.
19. [Dimension: code_efficiency] [Weight: 3] The chat workflow sends retrieved chunks to the local chat model instead of sending entire source documents.
