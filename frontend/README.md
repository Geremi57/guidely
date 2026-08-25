# Guidely Knowledge Hub

Build the complete frontend for an internal knowledge assistant called Guidely using React + Vite + JavaScript (JSX).

Important constraints

Use JavaScript/JSX, NOT TypeScript/TSX.

This is an existing React/Vite project. Build the frontend inside the existing project.

Do NOT create or modify a backend.

Do NOT replace the FastAPI architecture.

The backend already exists separately and exposes REST endpoints.

Keep the frontend modular and easy to understand.

Use reusable React components.

Keep API communication separate from presentation components.

Do not add authentication, chat history, tags, or other bonus features unless they are necessary for the core UI.

Do not hard-code fake search results in the final implementation.

The application must communicate with the real FastAPI backend.

Product

Guidely is an internal knowledge assistant.

The workflow is:

User enters a natural-language question.

React sends the question to the FastAPI backend.

FastAPI performs embedding generation, vector similarity search, and LLM generation.

Backend returns a concise answer and the sources used.

React displays the answer and the supporting source documents/snippets.

There is also an admin page where users can upload .txt documents and trigger document re-indexing.

Backend API

The frontend should communicate with:

http://127.0.0.1:8000

Search

POST:

/api/search

Request:

{
  "query": "How many vacation days do employees receive?"
}


Successful response:

{
  "query": "How many vacation days do employees receive?",
  "answer": "Employees are entitled to 20 days of annual leave per calendar year.",
  "sources": [
    {
      "file": "leave-policy.txt",
      "text": "Employees are entitled to 20 days of annual leave per calendar year.",
      "distance": 0.86
    }
  ]
}


The exact number and contents of sources may vary.

Display:

The generated answer prominently.

The source filename.

The source snippet.

The relevance/distance information if useful.

Multiple sources when returned by the backend.

Upload document

POST:

/api/documents/upload

Use multipart/form-data.

The request should contain:

file

Only .txt files are currently supported by the backend.

Re-index documents

POST:

/api/documents/reindex

Successful response looks like:

{
  "message": "Documents reindexed successfully.",
  "files": 5,
  "chunks": 9
}


Display the number of files and chunks after a successful re-index.

Pages

Create two main pages.

1. Search page

This is the main page.

It should contain:

Guidely branding

Short description of the application

Large question/search input

Search button

Loading state

Answer section

Sources section

Friendly error state

Example question:

"How many vacation days do employees receive?"

The answer should be visually prioritized.

Sources should clearly communicate:

"Sources used"

Each source should display:

File name

Relevant snippet

Optional relevance score

If no sources are returned, display a clear message instead of rendering an empty source section.

If the backend returns an error, display a friendly error message rather than a raw stack trace.

Examples:

"Please enter a question."

"No relevant documents were found."

"The knowledge assistant is currently unavailable. Please try again."

2. Admin page

Create a simple document management dashboard.

It should contain:

Upload

File picker

Upload button

Only allow .txt files

Loading state while uploading

Success/error feedback

Re-index

Include a clear "Re-index documents" button.

When clicked:

Show loading state.

Call /api/documents/reindex.

Display successful indexing information:

Number of files

Number of chunks

Display friendly errors if indexing fails.

The admin page does NOT need authentication for this implementation.

Navigation

Create a simple navigation/header with:

Guidely

Ask a Question

Admin

Use React routing if appropriate.

The navigation should make it easy to move between the search page and admin page.

Component structure

Prefer a structure similar to:

src/
├── components/
│   ├── SearchBar.jsx
│   ├── AnswerCard.jsx
│   ├── SourceCard.jsx
│   ├── LoadingState.jsx
│   ├── ErrorMessage.jsx
│   └── DocumentUploader.jsx
│
├── pages/
│   ├── SearchPage.jsx
│   └── AdminPage.jsx
│
├── services/
│   └── api.js
│
├── App.jsx
└── main.jsx


You may adjust the structure if necessary, but keep responsibilities separated.

API service

Create a small API service module rather than putting fetch calls throughout components.

For example:

searchDocuments(query)
uploadDocument(file)
reindexDocuments()


The service should communicate with:

http://127.0.0.1:8000


Do not duplicate API URLs throughout components.

Prefer an environment variable such as:

VITE_API_URL=http://127.0.0.1:8000


and use that as the API base URL.

Do not place API keys or secrets in the frontend.

UI/UX

Create a clean, professional internal knowledge-tool interface.

Visual direction:

Modern

Minimal

Professional

Easy to scan

Good spacing

Clear typography

Accessible contrast

Responsive layout

Desktop-first but usable on smaller screens

The search page should feel like a knowledge/search product rather than a generic CRUD dashboard.

The answer should be the visual focus.

Sources should appear beneath the answer in clearly separated cards.

The admin page should feel like a simple internal document-management interface.

Loading states

Implement loading states for:

Searching

Uploading

Re-indexing

Disable relevant buttons while requests are running to prevent duplicate requests.

Error handling

Handle:

Empty query

Backend unavailable

HTTP 400

HTTP 404

HTTP 500

Upload failure

Re-index failure

No search results

Invalid file type

Never show raw backend stack traces to the user.

Important architecture rule

Do NOT make the frontend perform embeddings, FAISS searches, or LLM calls.

React is responsible only for:

User interaction
      ↓
HTTP request
      ↓
FastAPI
      ↓
HTTP response
      ↓
UI rendering


The backend owns:

Documents
   ↓
Parsing
   ↓
Chunking
   ↓
Embeddings
   ↓
FAISS
   ↓
Retrieval
   ↓
LLM
   ↓
Answer + Sources


Do not fabricate backend data

The frontend should display whatever valid sources the backend returns.

Do not create fake documents or fake answers as part of the application logic.

Use the provided API response structure.

Deliverable

Build the complete frontend UI and component structure in JSX.

Make sure the project can run with:

npm run dev


and that the frontend is ready to communicate with the existing FastAPI backend running at:

http://127.0.0.1:8000


Do not implement backend functionality. Do not convert the project to TypeScript.

This project was built with [Lovable](https://lovable.dev).

**Live app**: https://guidely-knowledge-hub.lovable.app

## Build with Lovable

Continue developing this project in the [Lovable editor](https://lovable.dev/projects/39be7d82-c940-45c0-96ca-7d6dee7c32cd).

- **Ship faster**: describe what you want to build and Lovable handles the code.
- **Stay in sync**: every change made in Lovable is committed straight to this repository.
- **Full ownership**: this code is yours. Push to `main` on GitHub and your changes sync back into Lovable, ready for your next prompt.

## Development

Prefer working locally? You need Node.js and npm — [install with nvm](https://github.com/nvm-sh/nvm#installing-and-updating).

```sh
git clone <this-repository-url>
cd <repository-name>
npm i
npm run dev
```
