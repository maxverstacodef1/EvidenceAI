# System Architecture

# EvidenceAI

Version: 1.0

---

# 1. Architecture Overview

EvidenceAI follows a Retrieval-Augmented Generation (RAG) architecture with a multi-agent workflow.

The application processes uploaded documents, converts them into searchable vector embeddings, retrieves relevant information based on user queries, and generates evidence-backed responses with citations.

The architecture is modular, allowing each AI agent to perform a dedicated responsibility.

---

# 2. High-Level Architecture

```
                React Frontend
                      │
                      ▼
                FastAPI Backend
                      │
        ┌─────────────┴─────────────┐
        │                           │
        ▼                           ▼
 PDF Processing Service      AI Agent Layer
        │                           │
        ▼                           ▼
   Text Chunking             Retriever Agent
        │                           │
        ▼                           ▼
 Embedding Generator       Verification Agent
        │                           │
        ▼                           ▼
     ChromaDB             Knowledge Agent
                                   │
                                   ▼
                            Citation Agent
                                   │
                                   ▼
                             Gemini Flash
```

---

# 3. Components

## Frontend

- React
- Vite
- Tailwind CSS

Responsibilities:
- Upload documents
- Display chat interface
- Show citations
- Display summaries
- Manage user interactions

---

## Backend

- FastAPI

Responsibilities:
- Receive uploaded files
- Process user requests
- Communicate with AI services
- Manage document indexing
- Return structured responses

---

## Document Processing

Responsibilities:

- Extract text from PDFs
- Split documents into chunks
- Generate embeddings
- Store vectors inside ChromaDB

---

## AI Agent Layer

### Retriever Agent

Finds the most relevant document chunks for the user's query.

---

### Knowledge Agent

Uses retrieved context to generate answers.

---

### Verification Agent

Ensures every answer is supported by retrieved evidence.

If sufficient evidence is unavailable, the system returns an appropriate message instead of generating unsupported information.

---

### Citation Agent

Attaches:

- document name
- page number
- supporting text

to every response.

---

### Summary Agent

Generates concise summaries of uploaded documents.

---

# 4. Data Flow

1. User uploads PDF.
2. Backend extracts text.
3. Text is divided into chunks.
4. Embeddings are generated.
5. Chunks are stored inside ChromaDB.
6. User asks a question.
7. Retriever Agent finds relevant chunks.
8. Verification Agent validates retrieved context.
9. Knowledge Agent generates the response.
10. Citation Agent attaches evidence.
11. Response is displayed in the frontend.

---

# 5. Technology Stack

| Layer | Technology |
|--------|------------|
| Frontend | React + Vite |
| Styling | Tailwind CSS |
| Backend | FastAPI |
| AI Model | Gemini Flash |
| Embeddings | Gemini Embeddings |
| Vector Database | ChromaDB |
| PDF Parsing | PyMuPDF |
| AI Framework | LangChain |

---

# 6. Scalability

The modular architecture allows new agents to be added without affecting existing functionality.

Examples:

- Compliance Agent
- Quiz Generator
- Flashcard Generator
- Document Comparison Agent

---

# 7. Security Considerations

- Uploaded documents remain isolated per session.
- No document content is used outside the user's uploaded data for answering questions.
- Answers are grounded in retrieved document context.