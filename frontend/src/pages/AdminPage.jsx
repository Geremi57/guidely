import { useEffect, useState } from "react";

import DocumentUploader from "../components/DocumentUploader.jsx";
import ReindexPanel from "../components/ReindexPanel.jsx";
import { getMetrics } from "../services/api.js";

function MetricCard({ label, value, description }) {
  return (
    <div className="rounded-xl border border-border bg-card p-5">
      <p className="text-sm font-medium text-muted-foreground">{label}</p>
      <p className="mt-2 text-3xl font-semibold tracking-tight text-foreground">
        {value}
      </p>
      {description && (
        <p className="mt-1 text-xs text-muted-foreground">{description}</p>
      )}
    </div>
  );
}

export default function AdminPage() {
  const [metrics, setMetrics] = useState(null);
  const [metricsError, setMetricsError] = useState("");
  const [loadingMetrics, setLoadingMetrics] = useState(true);

  async function loadMetrics() {
    try {
      setLoadingMetrics(true);
      setMetricsError("");

      const data = await getMetrics();
      setMetrics(data);
    } catch (error) {
      setMetricsError(error.message);
    } finally {
      setLoadingMetrics(false);
    }
  }

  useEffect(() => {
    loadMetrics();
  }, []);

  return (
    <div className="mx-auto max-w-5xl px-6 py-14">
      <div>
        <h1 className="text-3xl font-semibold tracking-tight text-foreground">
          Document management
        </h1>

        <p className="mt-2 text-base text-muted-foreground">
          Upload knowledge files, rebuild the search index, and monitor the
          assistant.
        </p>
      </div>

      <div className="mt-8 space-y-6">
        <DocumentUploader />
        <ReindexPanel />

        <section className="rounded-2xl border border-border bg-card p-6">
          <div className="flex items-center justify-between gap-4">
            <div>
              <h2 className="text-xl font-semibold text-foreground">
                System metrics
              </h2>

              <p className="mt-1 text-sm text-muted-foreground">
                Live statistics from the knowledge assistant backend.
              </p>
            </div>

            <button
              type="button"
              onClick={loadMetrics}
              disabled={loadingMetrics}
              className="rounded-lg border border-border px-4 py-2 text-sm font-medium text-foreground transition hover:bg-muted disabled:cursor-not-allowed disabled:opacity-50"
            >
              {loadingMetrics ? "Refreshing..." : "Refresh"}
            </button>
          </div>

          {metricsError && (
            <div className="mt-6 rounded-lg border border-destructive/30 bg-destructive/10 p-4 text-sm text-destructive">
              {metricsError}
            </div>
          )}

          {loadingMetrics && !metrics ? (
            <div className="mt-6 text-sm text-muted-foreground">
              Loading metrics...
            </div>
          ) : metrics ? (
            <div className="mt-6 space-y-8">
              <div>
                <h3 className="mb-4 text-sm font-semibold uppercase tracking-wide text-muted-foreground">
                  Usage
                </h3>

                <div className="grid gap-4 sm:grid-cols-3">
                  <MetricCard
                    label="Documents"
                    value={metrics.documents ?? 0}
                    description="Indexed knowledge files"
                  />

                  <MetricCard
                    label="Chunks"
                    value={metrics.chunks ?? 0}
                    description="Searchable document chunks"
                  />

                  <MetricCard
                    label="Queries served"
                    value={metrics.queries_served ?? 0}
                    description="Questions processed"
                  />
                </div>
              </div>

              <div>
                <h3 className="mb-4 text-sm font-semibold uppercase tracking-wide text-muted-foreground">
                  Performance
                </h3>

                <div className="grid gap-4 sm:grid-cols-2">
                  <MetricCard
                    label="Median latency"
                    value={`${metrics.latency?.median_ms ?? 0} ms`}
                    description="Typical question response time"
                  />

                  <MetricCard
                    label="P95 latency"
                    value={`${metrics.latency?.p95_ms ?? 0} ms`}
                    description="95th percentile response time"
                  />
                </div>
              </div>

              <div>
                <h3 className="mb-4 text-sm font-semibold uppercase tracking-wide text-muted-foreground">
                  Embedding cache
                </h3>

                <div className="grid gap-4 sm:grid-cols-3">
                  <MetricCard
                    label="Cache hits"
                    value={metrics.embedding_cache?.hits ?? 0}
                  />

                  <MetricCard
                    label="Cache misses"
                    value={metrics.embedding_cache?.misses ?? 0}
                  />

                  <MetricCard
                    label="Hit rate"
                    value={`${Math.round(
                      (metrics.embedding_cache?.hit_rate ?? 0) * 100,
                    )}%`}
                  />
                </div>
              </div>

              <div>
                <h3 className="mb-4 text-sm font-semibold uppercase tracking-wide text-muted-foreground">
                  Errors
                </h3>

                <div className="rounded-xl border border-border bg-background p-5">
                  {metrics.errors &&
                  Object.keys(metrics.errors).length > 0 ? (
                    <div className="space-y-3">
                      {Object.entries(metrics.errors).map(([type, count]) => (
                        <div
                          key={type}
                          className="flex items-center justify-between border-b border-border pb-3 last:border-0 last:pb-0"
                        >
                          <span className="text-sm text-muted-foreground">
                            {type.replaceAll("_", " ")}
                          </span>

                          <span className="font-semibold text-foreground">
                            {count}
                          </span>
                        </div>
                      ))}
                    </div>
                  ) : (
                    <p className="text-sm text-muted-foreground">
                      No errors recorded.
                    </p>
                  )}
                </div>
              </div>
            </div>
          ) : null}
        </section>
      </div>
    </div>
  );
}