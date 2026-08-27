from pathlib import Path
from dotenv import load_dotenv

from services.faiss_store import FaissStore
from services.indexer import index_document
from services.retriever import retrieve
from services.llm import generate_answer

load_dotenv()

DATA_DIR = Path("data/sample-docs")

# Each question has the document we expect to appear in the top 3.
EVALUATION_QUERIES = [
    {
        "question": "How many paid vacation days do employees receive each year?",
        "expected_source": "policy.txt",
    },
    {
        "question": "How far in advance must employees request planned vacation?",
        "expected_source": "faq.txt",
    },
    {
        "question": "How do employees request planned vacation?",
        "expected_source": "guide.txt",
    },
    {
        "question": "What should an employee do if they need emergency leave?",
        "expected_source": "policy.txt",
    },
    {
        "question": "Are employees allowed to work remotely?",
        "expected_source": "policy.txt",
    },
    {
        "question": "What are the requirements for working remotely?",
        "expected_source": "guide.txt",
    },
    {
        "question": "Who is eligible for health insurance?",
        "expected_source": "policy.txt",
    },
    {
        "question": "Who should employees contact about health insurance?",
        "expected_source": "faq.txt",
    },
    {
        "question": "What should a new employee do during their first week?",
        "expected_source": "onboarding.txt",
    },
    {
        "question": "What should a new employee have access to on their first day?",
        "expected_source": "onboarding.txt",
    },
    {
        "question": "Who should I contact if I have questions about my role during onboarding?",
        "expected_source": "onboarding.txt",
    },
    {
        "question": "How should employees report a security incident?",
        "expected_source": "policy.txt",
    },
    {
        "question": "What counts as a security incident?",
        "expected_source": "security.txt",
    },
    {
        "question": "What should I do if I receive a suspicious email?",
        "expected_source": "faq.txt",
    },
    {
        "question": "What should I do if my company device is lost or stolen?",
        "expected_source": "security.txt",
    },
]


def build_store():
    store = FaissStore()

    for file_path in sorted(DATA_DIR.glob("*.txt")):
        count = index_document(file_path, store)
        print(f"Indexed {file_path.name}: {count} chunks")

    return store


def run_evaluation():
    store = build_store()

    retrieval_hits = 0
    reference_hits = 0

    print("\n" + "=" * 70)
    print("GUIDELY EVALUATION")
    print("=" * 70)

    for number, item in enumerate(EVALUATION_QUERIES, start=1):
        question = item["question"]
        expected_source = item["expected_source"]

        print(f"\n[{number}/{len(EVALUATION_QUERIES)}] {question}")
        print(f"Expected source: {expected_source}")

        results = retrieve(question, store, k=3)

        retrieved_files = [result["file"] for result in results]

        retrieval_hit = expected_source in retrieved_files

        if retrieval_hit:
            retrieval_hits += 1

        print(
            "Retrieval@3: "
            + ("PASS" if retrieval_hit else "FAIL")
        )

        for rank, result in enumerate(results, start=1):
            print(
                f"  {rank}. {result['file']} "
                f"(distance={result['distance']:.4f})"
            )

        # Generate an answer and check whether the expected document
        # appears in the returned references.
        try:
            response = generate_answer(
                question,
                results,
            )

            sources = response.get("sources", [])

            referenced_files = [
                source.get("file")
                for source in sources
                if isinstance(source, dict)
            ]

            reference_hit = expected_source in referenced_files

            if reference_hit:
                reference_hits += 1

            print(
                "Reference coverage: "
                + ("PASS" if reference_hit else "FAIL")
            )

            print(f"Answer: {response.get('answer', '')}")

            print("Referenced sources:")
            for source in sources:
                print(f"  - {source.get('file')}")

        except Exception as exc:
            print(f"Reference coverage: ERROR - {exc}")

    total = len(EVALUATION_QUERIES)

    retrieval_rate = (retrieval_hits / total) * 100
    reference_rate = (reference_hits / total) * 100

    print("\n" + "=" * 70)
    print("EVALUATION RESULTS")
    print("=" * 70)

    print(f"Total queries:              {total}")
    print(
        f"Retrieval@3:                "
        f"{retrieval_hits}/{total} ({retrieval_rate:.1f}%)"
    )
    print(
        f"Answer reference coverage:  "
        f"{reference_hits}/{total} ({reference_rate:.1f}%)"
    )

    print("\nTargets:")
    print("Retrieval@3:                >= 80%")
    print("Answer reference coverage:  >= 90%")

    print("\nStatus:")

    print(
        "Retrieval@3: "
        + ("PASS" if retrieval_rate >= 80 else "FAIL")
    )

    print(
        "Answer reference coverage: "
        + ("PASS" if reference_rate >= 90 else "FAIL")
    )


if __name__ == "__main__":
    run_evaluation()
