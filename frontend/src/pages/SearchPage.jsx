import { useState } from "react";
import SearchBar from "../components/SearchBar.jsx";
import AnswerCard from "../components/AnswerCard.jsx";
import SourceList from "../components/SourceList.jsx";
import LoadingState from "../components/LoadingState.jsx";
import ErrorMessage from "../components/ErrorMessage.jsx";
import { searchDocuments } from "../services/api.js";

const EXAMPLE_QUESTION = "How many vacation days do employees receive?";

export default function SearchPage() {
  const [query, setQuery] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [result, setResult] = useState(null);

  async function handleSearch() {
    const trimmed = query.trim();
    if (!trimmed) {
      setError("Please enter a question.");
      setResult(null);
      return;
    }
    setLoading(true);
    setError("");
    setResult(null);
    try {
      const data = await searchDocuments(trimmed);
      if (!data?.answer) {
        setError("No relevant documents were found.");
      } else {
        setResult(data);
      }
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="mx-auto max-w-3xl px-6 py-14">
      <div className="text-center">
        <h1 className="text-4xl font-semibold tracking-tight text-foreground sm:text-5xl">
          Ask Guidely
        </h1>
        <p className="mx-auto mt-3 max-w-xl text-base text-muted-foreground">
          Your internal knowledge assistant. Ask a question in plain language and
          get a concise answer with the documents it came from.
        </p>
      </div>

      <div className="mt-8">
        <SearchBar
          value={query}
          onChange={setQuery}
          onSubmit={handleSearch}
          loading={loading}
          example={EXAMPLE_QUESTION}
        />
      </div>

      <div className="mt-8 space-y-6">
        {loading ? <LoadingState label="Searching your knowledge base…" /> : null}
        {!loading ? <ErrorMessage message={error} /> : null}
        {result && !loading ? (
          <>
            <AnswerCard query={result.query} answer={result.answer} />
            <SourceList sources={result.sources} />
          </>
        ) : null}
      </div>
    </div>
  );
}
