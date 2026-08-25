import { createFileRoute } from "@tanstack/react-router";
import SearchPage from "../pages/SearchPage.jsx";

export const Route = createFileRoute("/")({
  head: () => ({
    meta: [
      { title: "Guidely — Internal Knowledge Assistant" },
      {
        name: "description",
        content:
          "Ask questions in plain language and get concise answers with the internal documents they came from.",
      },
      { property: "og:title", content: "Guidely — Internal Knowledge Assistant" },
      {
        property: "og:description",
        content:
          "Ask questions in plain language and get concise answers with source documents.",
      },
    ],
  }),
  component: SearchPage,
});
