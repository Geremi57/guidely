const API_BASE_URL =
  import.meta.env.VITE_API_URL?.replace(/\/$/, "") || "http://127.0.0.1:8000";

const FRIENDLY_ERRORS = {
  400: "That request wasn't valid. Please check your input and try again.",
  404: "No relevant documents were found.",
  413: "That file is too large to upload.",
  415: "Only .txt files are supported right now.",
  500: "The knowledge assistant is currently unavailable. Please try again.",
};

function friendlyStatusMessage(status) {
  return (
    FRIENDLY_ERRORS[status] ||
    (status >= 500
      ? "The knowledge assistant is currently unavailable. Please try again."
      : "Something went wrong with that request. Please try again.")
  );
}

async function request(path, options = {}) {
  let response;
  try {
    response = await fetch(`${API_BASE_URL}${path}`, options);
  } catch {
    throw new Error(
      "Can't reach the knowledge assistant. Make sure the service is running and try again.",
    );
  }

  let payload = null;
  try {
    payload = await response.json();
  } catch {
    payload = null;
  }

  if (!response.ok) {
    const detail =
      typeof payload?.detail === "string"
        ? payload.detail
        : typeof payload?.message === "string"
          ? payload.message
          : null;
    throw new Error(detail || friendlyStatusMessage(response.status));
  }

  return payload;
}

export function searchDocuments(query) {
  return request("/api/search", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ query }),
  });
}

export function uploadDocument(file) {
  const formData = new FormData();
  formData.append("file", file);
  return request("/api/documents/upload", {
    method: "POST",
    body: formData,
  });
}

export function reindexDocuments() {
  return request("/api/documents/reindex", { method: "POST" });
}

export function getMetrics() {
  return request("/api/metrics");
}

export { API_BASE_URL };
