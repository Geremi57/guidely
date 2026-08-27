# Guidely

Guidely is an internal knowledge assistant that allows users to ask questions about company policies, guides, FAQs, onboarding information, and security documentation.

Instead of manually searching through multiple documents, users can ask questions in plain language and receive a concise answer together with the source documents used to generate the response.

## Features

- Natural-language knowledge search
- Semantic document retrieval using vector embeddings
- FAISS vector similarity search
- LLM-generated answers using retrieved document context
- Source references for generated answers
- Document upload through the admin interface
- Document re-indexing
- Persistent embedding cache for unchanged documents
- Retrieval evaluation tooling
- Backend latency and error metrics
- Embedding cache metrics
- Health check endpoint
- Friendly frontend error states
- Five sample knowledge documents

## Architecture

Guidely consists of a React/Vite frontend and a FastAPI backend.

```text
                    ┌─────────────────────┐
                    │     React / Vite    │
                    │      Frontend       │
                    └──────────┬──────────┘
                               │
                               │ HTTP / JSON
                               ▼
                    ┌─────────────────────┐
                    │       FastAPI       │
                    │       Backend       │
                    └──────────┬──────────┘
                               │
              ┌────────────────┼────────────────┐
              │                │                │
              ▼                ▼                ▼
        Document          Embeddings        Search Query
        Processing                         Embedding
              │                │                │
              ▼                ▼                ▼
          Parsing          Cache           FAISS Search
              │                                 │
              ▼                                 ▼
          Chunking                         Top-k Chunks
              │                                 │
              └──────────────┬──────────────────┘
                             ▼
                       OpenRouter LLM
                             │
                             ▼
                   Answer + Source References
```

### How the Pipeline Works

#### 1. Document ingestion

Documents are stored in:

```
backend/data/sample-docs/
```

The current dataset contains:

- `faq.txt`
- `guide.txt`
- `onboarding.txt`
- `policy.txt`
- `security.txt`

The backend reads supported `.txt` files and converts them into raw text.

#### 2. Chunking

Long documents are split into smaller passages before embedding.

The current chunker separates documents by paragraphs and groups them into chunks of approximately 500 characters.

This allows the retrieval system to search smaller, more relevant sections instead of entire documents.

#### 3. Embeddings

Each document chunk is converted into a vector embedding using:

```
all-MiniLM-L6-v2
```

The embeddings are stored in a FAISS vector index.

#### 4. Embedding cache

Guidely caches document embeddings in:

```
backend/data/embedding_cache.json
```

A SHA-256 hash of each document is stored with its cached embeddings.

When a document has not changed, its existing embeddings are reused instead of being generated again.

If the document changes, the hash changes and the document is embedded again.

#### 5. Question answering

When a user submits a question:

1. The question is converted into an embedding.
2. FAISS searches for the most relevant document chunks.
3. The top three chunks are retrieved.
4. The retrieved chunks and original question are sent to the LLM.
5. The LLM generates a concise answer.
6. The response includes the answer and referenced source documents.

The LLM is instructed to use only the retrieved sources and to state when the information cannot be found.

## Project Structure

```
guidely/
│
├── frontend/
│   ├── public/
│   └── src/
│       ├── components/
│       │   ├── AnswerCard.jsx
│       │   ├── DocumentUploader.jsx
│       │   ├── ErrorMessage.jsx
│       │   ├── Header.jsx
│       │   ├── LoadingState.jsx
│       │   ├── ReindexPanel.jsx
│       │   ├── SearchBar.jsx
│       │   ├── SourceCard.jsx
│       │   └── SourceList.jsx
│       │
│       ├── pages/
│       │   ├── AdminPage.jsx
│       │   └── SearchPage.jsx
│       │
│       ├── services/
│       │   └── api.js
│       │
│       └── ...
│
├── backend/
│   ├── main.py
│   │
│   ├── routes/
│   │   ├── documents.py
│   │   ├── metrics.py
│   │   └── search.py
│   │
│   ├── services/
│   │   ├── embeddings.py
│   │   ├── embeddings_cache.py
│   │   ├── faiss_store.py
│   │   ├── index_store.py
│   │   ├── indexer.py
│   │   ├── llm.py
│   │   ├── parser.py
│   │   ├── chunker.py
│   │   └── retriever.py
│   │
│   ├── data/
│   │   ├── sample-docs/
│   │   │   ├── faq.txt
│   │   │   ├── guide.txt
│   │   │   ├── onboarding.txt
│   │   │   ├── policy.txt
│   │   │   └── security.txt
│   │   └── embedding_cache.json
│   │
│   ├── test_retriever.py
│   ├── test_rag.py
│   └── test_evaluation.py
│
├── README.md
└── .env
```

## Running the Project

### Backend

Navigate to the backend:

```bash
cd backend
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```
OPENROUTER_API_KEY=your_api_key_here
```

Start FastAPI:

```bash
uvicorn main:app --reload
```

The backend will run at:

```
http://127.0.0.1:8000
```

Health check:

```bash
curl http://127.0.0.1:8000/health
```

Expected:

```json
{
  "status": "healthy"
}
```

### Frontend

Navigate to the frontend:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

The frontend communicates with the backend through the API URL configured by:

```
VITE_API_URL=http://127.0.0.1:8000
```

## API Endpoints

### Search

```
POST /api/search
```

Example:

```bash
curl -X POST http://127.0.0.1:8000/api/search \
  -H "Content-Type: application/json" \
  -d '{"query":"How many vacation days do employees receive?"}'
```

Example response:

```json
{
  "query": "How many vacation days do employees receive?",
  "answer": "Employees receive 24 paid vacation days per calendar year.",
  "sources": [
    {
      "file": "policy.txt",
      "snippet": "Employees receive 24 paid vacation days per calendar year."
    }
  ]
}
```

### Upload a document

```
POST /api/documents/upload
```

Only `.txt` files are currently supported.

### Re-index documents

```
POST /api/documents/reindex
```

Example:

```bash
curl -X POST http://127.0.0.1:8000/api/documents/reindex
```

Example response:

```json
{
  "message": "Documents reindexed successfully.",
  "files": 5,
  "chunks": 22
}
```

### Health

```
GET /health
```

Returns:

```json
{
  "status": "healthy"
}
```

### Metrics

```
GET /api/metrics
```

The metrics endpoint reports:

- Number of indexed documents
- Number of indexed chunks
- Queries served
- Median query latency
- P95 query latency
- Embedding cache hits
- Embedding cache misses
- Cache hit rate
- Recorded error types

Example:

```json
{
  "documents": 5,
  "chunks": 22,
  "queries_served": 3,
  "latency": {
    "median_ms": 3222.27,
    "p95_ms": 10339.07
  },
  "embedding_cache": {
    "hits": 10,
    "misses": 0,
    "hit_rate": 1.0
  },
  "errors": {
    "no_results": 2
  }
}
```

## Admin Workflow

The admin page provides two primary operations:

**Upload**

An administrator can upload a new `.txt` knowledge document.

**Re-index**

After documents are added or changed, the administrator can trigger re-indexing.

The indexing process:

```
Documents
   ↓
Parse
   ↓
Chunk
   ↓
Check embedding cache
   ↓
Generate embeddings if necessary
   ↓
Store vectors in FAISS
```

## Testing

Guidely includes separate tests for different parts of the retrieval pipeline.

### Retriever testing

Run:

```bash
python3 test_retriever.py
```

This verifies that questions retrieve relevant document chunks.

### RAG testing

Run:

```bash
python3 test_rag.py
```

This tests the complete retrieval + LLM answer generation pipeline.

### Evaluation

Run:

```bash
python3 test_evaluation.py
```

The evaluation uses 15 questions whose answers exist in the sample documents.

The evaluation checks:

- Retrieval@3
- Answer reference coverage

## Testing & Metrics

The evaluation produced the following results:

| Metric | Result | Target | Status |
|---|---|---|---|
| Retrieval@3 | 14/15 (93.3%) | ≥ 80% | PASS |
| Answer reference coverage | 14/15 (93.3%) | ≥ 90% | PASS |
| Embedding cache hit rate | 100% | 100% | PASS |
| Documents indexed | 5 | 5+ | PASS |
| Chunks indexed | 22 | — | PASS |
| Empty query handling | HTTP 400 | 4xx/5xx | PASS |
| No-results handling | Clean response | Clear error/result | PASS |

### Retrieval@3

Retrieval@3 measures whether the expected source document appears among the three highest-ranked retrieved chunks.

Current result: **14/15 = 93.3%**

This exceeds the required target of 80%.

### Answer reference coverage

This measures whether generated answers contain at least one correct source reference.

Current result: **14/15 = 93.3%**

This exceeds the required target of 90%.

### Embedding cache

Repeated indexing of unchanged documents uses the cached embeddings instead of generating new embeddings.

Observed result:

- Cache hits: 10
- Cache misses: 0
- Hit rate: 100%

### Latency

Latency is automatically recorded by the backend from the beginning of question processing until the final response is generated.

The metrics endpoint exposes:

- `median_ms`
- `p95_ms`

Example observed values during local development:

- Median latency: 3222.27 ms
- P95 latency: 10339.07 ms

These measurements include the LLM response time and therefore can vary depending on model/API response time and local development conditions.

## Failure Handling

Guidely handles several failure cases.

### Empty query

Submitting an empty or whitespace-only query returns HTTP 400:

```json
{
  "detail": "Query cannot be empty."
}
```

### No relevant results

If no relevant document chunks are found, the API returns a response indicating that the information could not be found rather than generating an unsupported answer.

### Missing LLM API key

The backend validates the `OPENROUTER_API_KEY` environment variable before creating the LLM client.

### Invalid uploads

The document upload endpoint currently restricts uploads to `.txt` files.

## Security

API keys are not stored in source code.

The backend reads the OpenRouter API key from:

```
OPENROUTER_API_KEY=your_api_key_here
```

The `.env` file should not be committed to Git.

Recommended `.gitignore` entries:

```
.env
.venv/
__pycache__/
*.pyc
```

## Design Decisions

### Why FAISS?

FAISS provides a lightweight local vector similarity search implementation that is suitable for this project and avoids requiring an external vector database during development.

### Why embeddings?

Keyword search can fail when the user's wording differs from the wording used in the documents.

Semantic embeddings allow questions such as:

> "Can I work from home?"

to retrieve content discussing:

> "Employees may work remotely..."

even though the wording is different.

### Why use retrieved context with the LLM?

The LLM is given only the retrieved document chunks and is instructed to answer using those sources.

This reduces the likelihood of the assistant inventing information that is not present in the knowledge base.

## Current Limitations

- Only `.txt` documents are currently supported.
- FAISS storage is currently in memory and must be rebuilt after a backend restart.
- The embedding cache is persisted separately from the FAISS index.
- Conversation history is not currently implemented.
- Document tags/categories are not currently implemented.
- Authentication and role-based access are not currently implemented.
- Query log export is not currently implemented.

These features were listed as optional bonuses in the exercise.

## Future Improvements

Possible future improvements include:

- PDF and DOCX document ingestion
- Persistent vector database
- Conversation history
- Document categories and filtering
- Reader/admin authentication
- Query log export
- Improved source highlighting
- Automated retrieval evaluation
- Better latency optimization
- Background indexing for larger document collections

## Technologies

### Frontend

- React
- Vite
- JavaScript
- Tailwind CSS

### Backend

- Python
- FastAPI
- Uvicorn

### AI / Retrieval

- Sentence Transformers
- all-MiniLM-L6-v2
- FAISS
- OpenRouter (OpenAI-compatible API)

### Data

- Plain-text knowledge documents
- JSON embedding cache

## Conclusion

Guidely demonstrates a complete retrieval-augmented generation workflow:

```
Upload documents
       ↓
Parse documents
       ↓
Chunk documents
       ↓
Generate embeddings
       ↓
Cache embeddings
       ↓
Store vectors in FAISS
       ↓
Embed user question
       ↓
Retrieve top-k chunks
       ↓
Send context to LLM
       ↓
Generate concise answer
       ↓
Return answer + sources
```

The current evaluation achieves:

- **93.3%** Retrieval@3
- **93.3%** Answer Reference Coverage

both exceeding the exercise's required targets.