import { createFileRoute } from "@tanstack/react-router";
import AdminPage from "../pages/AdminPage.jsx";

export const Route = createFileRoute("/admin")({
  head: () => ({
    meta: [
      { title: "Admin — Guidely Document Management" },
      {
        name: "description",
        content:
          "Upload .txt knowledge documents and re-index the Guidely search index.",
      },
      { property: "og:title", content: "Admin — Guidely Document Management" },
      {
        property: "og:description",
        content: "Upload documents and rebuild the Guidely knowledge index.",
      },
    ],
  }),
  component: AdminPage,
});
