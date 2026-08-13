import { useState } from "react";
import { reindexDocuments } from "../services/api.js";
import LoadingState from "./LoadingState.jsx";
import ErrorMessage from "./ErrorMessage.jsx";

export default function ReindexPanel() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [result, setResult] = useState(null);

  async function handleReindex() {
    setLoading(true);
    setError("");
    setResult(null);
    try {
      const data = await reindexDocuments();
      setResult(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <section className="rounded-2xl border border-border bg-card p-6 shadow-sm">
      <h2 className="text-lg font-semibold text-foreground">Re-index documents</h2>
      <p className="mt-1 text-sm text-muted-foreground">
        Rebuild the search index after adding or changing documents.
      </p>

      <button
        type="button"
        onClick={handleReindex}
        disabled={loading}
        className="mt-5 inline-flex items-center justify-center rounded-xl border border-border bg-secondary px-5 py-2.5 text-sm font-semibold text-secondary-foreground transition-colors hover:bg-secondary/80 disabled:cursor-not-allowed disabled:opacity-60"
      >
        {loading ? "Re-indexing…" : "Re-index documents"}
      </button>

      <div className="mt-4 space-y-3">
        {loading ? <LoadingState label="Rebuilding the index…" /> : null}
        <ErrorMessage message={error} />
        {result ? (
          <div className="rounded-xl border border-border bg-muted/50 px-4 py-4">
            <p className="text-sm font-medium text-foreground">
              {result.message || "Documents reindexed successfully."}
            </p>
            <dl className="mt-3 grid grid-cols-2 gap-3">
              <div className="rounded-lg bg-background px-3 py-2">
                <dt className="text-xs uppercase tracking-wide text-muted-foreground">
                  Files
                </dt>
                <dd className="text-xl font-semibold text-foreground">
                  {result.files ?? "—"}
                </dd>
              </div>
              <div className="rounded-lg bg-background px-3 py-2">
                <dt className="text-xs uppercase tracking-wide text-muted-foreground">
                  Chunks
                </dt>
                <dd className="text-xl font-semibold text-foreground">
                  {result.chunks ?? "—"}
                </dd>
              </div>
            </dl>
          </div>
        ) : null}
      </div>
    </section>
  );
}
