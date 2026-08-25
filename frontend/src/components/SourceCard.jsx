export default function SourceCard({ source, index }) {
  const score =
    typeof source?.distance === "number" ? source.distance.toFixed(2) : null;

  return (
    <article className="rounded-xl border border-border bg-card p-5">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <div className="flex items-center gap-2">
          <span className="flex h-6 w-6 items-center justify-center rounded-md bg-secondary text-xs font-semibold text-secondary-foreground">
            {index + 1}
          </span>
          <span className="text-sm font-semibold text-foreground">
            {source?.file || "Unknown file"}
          </span>
        </div>
        {score ? (
          <span className="rounded-full bg-muted px-2.5 py-1 text-xs font-medium text-muted-foreground">
            relevance {score}
          </span>
        ) : null}
      </div>
      {source?.text ? (
        <p className="mt-3 border-l-2 border-border pl-4 text-sm leading-relaxed text-muted-foreground">
          {source.text}
        </p>
      ) : null}
    </article>
  );
}
