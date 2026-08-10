import json
import os
from typing import Any, Dict, List

from openai import OpenAI


def create_llm_client() -> OpenAI:
    api_key = os.getenv("OPENROUTER_API_KEY")

    if not api_key:
        raise RuntimeError("OPENROUTER_API_KEY is not configured.")

    return OpenAI(
        api_key=api_key,
        base_url="https://openrouter.ai/api/v1",
    )


def generate_answer(
    question: str,
    sources: List[Dict[str, Any]],
) -> Dict[str, Any]:
    """
    Generate an answer using the user's question and retrieved sources.

    The LLM is instructed to answer only from the supplied sources
    and return the answer together with its referenced sources.
    """

    if not question.strip():
        raise ValueError("Question cannot be empty.")

    if not sources:
        raise ValueError("No sources were provided.")

    context_parts = []

    for index, source in enumerate(sources, start=1):
        context_parts.append(
            f"[SOURCE {index}]\n"
            f"File: {source['file']}\n"
            f"Content:\n{source['text']}"
        )

    context = "\n\n".join(context_parts)

    prompt = f"""
You are an internal knowledge assistant.

Answer the user's question using ONLY the provided sources.

If the sources do not contain enough information to answer the question,
say that the information was not found in the provided documents.

Keep the answer concise and easy to understand.

Return valid JSON with exactly this structure:

{{
  "answer": "your concise answer",
  "sources": [
    {{
      "file": "source filename",
      "snippet": "relevant supporting text"
    }}
  ]
}}

Question:
{question}

Sources:
{context}
"""

    client = create_llm_client()

    response = client.chat.completions.create(
        model="openai/gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
        temperature=0,
    )

    content = response.choices[0].message.content

    if not content:
        raise RuntimeError("The LLM returned an empty response.")

    try:
        return json.loads(content)
    except json.JSONDecodeError as exc:
        raise RuntimeError("The LLM returned invalid JSON.") from exc