import { Link } from "@tanstack/react-router";

export default function Header() {
  const linkClass =
    "rounded-lg px-3 py-2 text-sm font-medium text-muted-foreground transition-colors hover:text-foreground";

  return (
    <header className="border-b border-border bg-card/70 backdrop-blur">
      <div className="mx-auto flex max-w-5xl items-center justify-between gap-4 px-6 py-4">
        <Link to="/" className="flex items-center gap-2">
          <span className="flex h-8 w-8 items-center justify-center rounded-lg bg-primary text-sm font-bold text-primary-foreground">
            G
          </span>
          <span className="text-base font-semibold tracking-tight text-foreground">
            Guidely
          </span>
        </Link>
        <nav className="flex items-center gap-1">
          <Link
            to="/"
            className={linkClass}
            activeProps={{ className: "rounded-lg bg-secondary px-3 py-2 text-sm font-semibold text-secondary-foreground" }}
            activeOptions={{ exact: true }}
          >
            Ask a Question
          </Link>
          <Link
            to="/admin"
            className={linkClass}
            activeProps={{ className: "rounded-lg bg-secondary px-3 py-2 text-sm font-semibold text-secondary-foreground" }}
          >
            Admin
          </Link>
        </nav>
      </div>
    </header>
  );
}
