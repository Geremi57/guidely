import DocumentUploader from "../components/DocumentUploader.jsx";
import ReindexPanel from "../components/ReindexPanel.jsx";

export default function AdminPage() {
  return (
    <div className="mx-auto max-w-3xl px-6 py-14">
      <h1 className="text-3xl font-semibold tracking-tight text-foreground">
        Document management
      </h1>
      <p className="mt-2 text-base text-muted-foreground">
        Upload knowledge files and rebuild the search index.
      </p>

      <div className="mt-8 space-y-6">
        <DocumentUploader />
        <ReindexPanel />
      </div>
    </div>
  );
}
