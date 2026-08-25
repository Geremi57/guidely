export default function LoadingState({ label = "Working on it…" }) {
  return (
    <div
      role="status"
      aria-live="polite"
      className="flex items-center gap-3 rounded-xl border border-border bg-card px-4 py-3 text-sm text-muted-foreground"
    >
      <span className="h-4 w-4 animate-spin rounded-full border-2 border-muted border-t-primary" />
      {label}
    </div>
  );
}
