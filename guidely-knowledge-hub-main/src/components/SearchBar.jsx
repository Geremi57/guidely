export default function SearchBar({ value, onChange, onSubmit, loading, example }) {
  function handleSubmit(event) {
    event.preventDefault();
    onSubmit();
  }

  return (
    <form onSubmit={handleSubmit} className="w-full">
      <div className="flex flex-col gap-3 rounded-2xl border border-border bg-card p-3 shadow-sm sm:flex-row sm:items-center">
        <label htmlFor="guidely-query" className="sr-only">
          Ask a question
        </label>
        <input
          id="guidely-query"
          type="text"
          value={value}
          onChange={(event) => onChange(event.target.value)}
          placeholder="Ask anything about your internal docs…"
          className="w-full flex-1 bg-transparent px-3 py-3 text-base text-foreground outline-none placeholder:text-muted-foreground"
          autoComplete="off"
        />
        <button
          type="submit"
          disabled={loading}
          className="inline-flex items-center justify-center rounded-xl bg-primary px-6 py-3 text-sm font-semibold text-primary-foreground transition-colors hover:bg-primary/90 disabled:cursor-not-allowed disabled:opacity-60"
        >
          {loading ? "Searching…" : "Search"}
        </button>
      </div>
      {example ? (
        <p className="mt-3 text-sm text-muted-foreground">
          Try:{" "}
          <button
            type="button"
            onClick={() => onChange(example)}
            className="font-medium text-accent-foreground underline underline-offset-4"
          >
            {example}
          </button>
        </p>
      ) : null}
    </form>
  );
}
