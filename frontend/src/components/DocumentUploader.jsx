import { useRef, useState } from "react";
import { uploadDocument } from "../services/api.js";
import LoadingState from "./LoadingState.jsx";
import ErrorMessage from "./ErrorMessage.jsx";

export default function DocumentUploader() {
  const inputRef = useRef(null);
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [success, setSuccess] = useState("");

  function handleFileChange(event) {
    const selected = event.target.files?.[0] || null;
    setSuccess("");
    if (selected && !selected.name.toLowerCase().endsWith(".txt")) {
      setFile(null);
      setError("Only .txt files are supported right now.");
      return;
    }
    setError("");
    setFile(selected);
  }

  async function handleUpload() {
    if (!file) {
      setError("Please choose a .txt file to upload.");
      return;
    }
    setLoading(true);
    setError("");
    setSuccess("");
    try {
      const result = await uploadDocument(file);
      setSuccess(result?.message || `"${file.name}" uploaded successfully.`);
      setFile(null);
      if (inputRef.current) inputRef.current.value = "";
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <section className="rounded-2xl border border-border bg-card p-6 shadow-sm">
      <h2 className="text-lg font-semibold text-foreground">Upload a document</h2>
      <p className="mt-1 text-sm text-muted-foreground">
        Add plain-text knowledge files. Only .txt is supported.
      </p>

      <div className="mt-5 flex flex-col gap-3 sm:flex-row sm:items-center">
        <input
          ref={inputRef}
          type="file"
          accept=".txt,text/plain"
          onChange={handleFileChange}
          aria-label="Choose a .txt document"
          className="w-full rounded-xl border border-border bg-background px-3 py-2.5 text-sm text-muted-foreground file:mr-3 file:rounded-lg file:border-0 file:bg-secondary file:px-3 file:py-1.5 file:text-sm file:font-medium file:text-secondary-foreground"
        />
        <button
          type="button"
          onClick={handleUpload}
          disabled={loading || !file}
          className="inline-flex shrink-0 items-center justify-center rounded-xl bg-primary px-5 py-2.5 text-sm font-semibold text-primary-foreground transition-colors hover:bg-primary/90 disabled:cursor-not-allowed disabled:opacity-60"
        >
          {loading ? "Uploading…" : "Upload"}
        </button>
      </div>

      <div className="mt-4 space-y-3">
        {loading ? <LoadingState label="Uploading document…" /> : null}
        <ErrorMessage message={error} />
        {success ? (
          <p className="rounded-xl border border-border bg-muted/50 px-4 py-3 text-sm text-foreground">
            {success}
          </p>
        ) : null}
      </div>
    </section>
  );
}
