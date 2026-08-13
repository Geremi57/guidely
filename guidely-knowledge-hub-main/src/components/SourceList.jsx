import SourceCard from "./SourceCard.jsx";

export default function SourceList({ sources }) {
  const items = Array.isArray(sources) ? sources : [];

  return (
    <section className="space-y-3">
      <h2 className="text-sm font-semibold uppercase tracking-[0.18em] text-muted-foreground">
        Sources used
      </h2>
      {items.length === 0 ? (
        <p className="rounded-xl border border-dashed border-border bg-muted/40 px-4 py-6 text-sm text-muted-foreground">
          No supporting documents were returned for this answer.
        </p>
      ) : (
        <div className="grid gap-3">
          {items.map((source, index) => (
            <SourceCard
              key={`${source?.file || "source"}-${index}`}
              source={source}
              index={index}
            />
          ))}
        </div>
      )}
    </section>
  );
}
