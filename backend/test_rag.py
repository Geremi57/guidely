from dotenv import load_dotenv

from services.faiss_store import FaissStore
from services.indexer import index_document
from services.retriever import retrieve
from services.llm import generate_answer
from pathlib import Path

load_dotenv()


DATA_DIR = Path("data/sample-docs")

def main():
    store = FaissStore()

    # Index our sample documents

    for file_path in DATA_DIR.glob("*.txt"):
        index_document(file_path, store)

    question = "How many working days before the start date must employees submit their leave requests through the employee portal?"

    # Retrieve relevant chunks
    results = retrieve(
        question,
        store,
        k=3,
    )

    print("\nRetrieved sources:")

    for result in results:
        print(f"\nFile: {result['file']}")
        print(f"Distance: {result['distance']}")
        print(f"Text: {result['text']}")

    # Generate the final answer using the retrieved context
    response = generate_answer(
        question,
        results,
    )

    print("\n====================")
    print("FINAL ANSWER")
    print("====================")

    print(response["answer"])

    print("\nSOURCES")

    for source in response["sources"]:
        print(f"- {source['file']}")
        print(f"  {source['snippet']}")


if __name__ == "__main__":
    main()  