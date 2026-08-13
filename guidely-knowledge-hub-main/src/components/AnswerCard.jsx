export default function AnswerCard({ query, answer }) {
  return (
    <section className="rounded-2xl border border-border bg-card p-6 shadow-sm sm:p-8">
      <p className="text-xs font-semibold uppercase tracking-[0.18em] text-muted-foreground">
        Answer
      </p>
      {query ? (
        <p className="mt-2 text-sm text-muted-foreground">“{query}”</p>
      ) : null}
      <p className="mt-4 text-xl leading-relaxed text-foreground sm:text-2xl">
        {answer}
      </p>
    </section>
  );
}
