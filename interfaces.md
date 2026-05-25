Requirement
Public local documents input location for approved .pdf and .docx files.
[Supported interface fields:
Path: Not explicitly stated in the task seed.
Name: local documents folder
Type: public file artifact
Input: Approved PDF and Word documents.
Output: Documents available for ingestion.
Description: User-facing folder where approved source documents are placed before ingestion.]
[Seed quote: “Place approved PDF and Word documents into a local documents folder.”]
[PDF section: What is the Expected Interface? / Expected Interface Format]
[Page: 76 / 31]
[Why accepted: The seed explicitly requires a user-facing local documents folder. This is a public file artifact because the user interacts with it directly before running ingestion. The exact path is not stated, so it must not be invented.]
Requirement
Public ingestion entry point that processes local approved documents.
[Supported interface fields:
Path: Not explicitly stated in the task seed.
Name: ingestion script
Type: CLI command / public script entry point
Input: Approved PDF and Word documents from the local documents folder.
Output: Extracted text split into chunks, embeddings generated, and records stored in local Chroma.
Description: Runs document ingestion by extracting text, chunking content, generating embeddings, and saving chunks, metadata, and embeddings.]
[Seed quote: “Run an ingestion script to extract text, split documents into chunks, and generate embeddings.”]
[PDF section: What is the Expected Interface? / Expected Interface Format]
[Page: 76 / 31]
[Why accepted: The seed explicitly names an ingestion script as something the user runs. It is a natural public entry point. The exact command, path, function name, and script filename are not stated, so they must not be invented.]
Requirement
Local Chroma persistence artifact for reusable indexed knowledge base.
[Supported interface fields:
Path: Not explicitly stated in the task seed.
Name: local Chroma database
Type: public persistence-related artifact
Input: Document chunks, metadata, and embeddings.
Output: Persisted local vector database reusable without re-indexing every time.
Description: Stores indexed document content and metadata on disk so retrieval can use the local knowledge base.]
[Seed quote: “Chroma Local persistent vector database used to store document chunks, metadata, and embeddings on disk so the knowledge base can be reused without re-indexing every time.”]
[PDF section: What is the Expected Interface? / Expected Interface Format]
[Page: 76 / 31]
[Why accepted: The seed explicitly requires persistent local storage as a public side effect of ingestion and retrieval. This is externally testable as a filesystem/database side effect. Exact directory and schema are not stated.]
Requirement
Public Gradio application entry point.
[Supported interface fields:
Path: Not explicitly stated in the task seed.
Name: Gradio application
Type: public UI application entry point
Input: User natural-language question.
Output: Chat response displayed in the interface with source references.
Description: Starts the lightweight web interface used to ask questions and receive grounded answers from retrieved source document chunks.]
[Seed quote: “Run the Gradio application.”]
[PDF section: What is the Expected Interface? / Expected Interface Format]
[Page: 76 / 31]
[Why accepted: The seed explicitly requires a Gradio application that the user runs. It is a natural public entry point. Exact file path, command, function name, and component name are not stated.]
Requirement
Public chat interaction surface.
[Supported interface fields:
Path: Not explicitly stated in the task seed.
Name: chat interface
Type: public UI surface
Input: Natural-language user question.
Output: Grounded answer based on retrieved source documents, including source references.
Description: Lets the user ask questions through a prompt box and view the conversation response with source references.]
[Seed quote: “provide a simple chat interface so a user can ask questions in natural language and receive grounded answers from the source documents.”]
[PDF section: What is the Expected Interface? / Expected Interface Format]
[Page: 76 / 31]
[Why accepted: The seed explicitly requires a user-facing chat interface. It is public and testable through UI-level or black-box interaction. Exact implementation details are not stated.]
Requirement
Public answer output contract includes source references.
[Supported interface fields:
Path: Not explicitly stated in the task seed.
Name: answer with source references
Type: public output contract
Input: Retrieved relevant document chunks and the user question.
Output: Grounded answer plus source references.
Description: The response must expose enough source reference information for the user to verify where the answer came from.]
[Seed quote: “The response should include source references so the user can verify where the answer came from.”]
[PDF section: What is the Expected Interface? / Expected Interface Format]
[Page: 76 / 31]
[Why accepted: The seed explicitly requires source references as part of the user-visible output. The exact schema, fields, labels, or format are not stated, so those must not be invented.]