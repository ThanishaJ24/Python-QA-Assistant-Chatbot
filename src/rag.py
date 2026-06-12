import os

from groq import Groq

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

from dotenv import load_dotenv

from config import (
    CHROMA_PATH,
    EMBEDDING_MODEL
)

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

print("Loading embeddings...")

embeddings = HuggingFaceEmbeddings(
    model_name=EMBEDDING_MODEL,
    encode_kwargs={
        "normalize_embeddings": True
    }
)

print("Loading ChromaDB...")

db = Chroma(
    persist_directory=CHROMA_PATH,
    embedding_function=embeddings
)


def retrieve_context(
    question: str,
    k: int = 5
):

    results = db.similarity_search(
        question,
        k=k
    )

    context = []

    sources = []

    for doc in results:

        context.append(
            doc.page_content
        )

        sources.append({
            "question_id":
                doc.metadata.get(
                    "question_id"
                ),

            "title":
                doc.metadata.get(
                    "title"
                ),

            "answer_score":
                doc.metadata.get(
                    "answer_score"
                )
        })

    return (
        "\n\n".join(context),
        sources
    )


def ask_question(
    question: str
):

    context, sources = (
        retrieve_context(
            question
        )
    )

    prompt = f"""
You are an expert Python programming assistant.

Use ONLY the provided context to answer the question.

Guidelines:
- Provide a clear and concise answer.
- Include code examples when relevant.
- Do not use external knowledge.
- If the answer cannot be determined from the context, respond exactly with:
  "I could not find a reliable answer in the knowledge base."

Context:
{context}

Question:
{question}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    answer = (
        response
        .choices[0]
        .message
        .content
    )

    return {
        "answer": answer,
        "sources": sources
    }


if __name__ == "__main__":

    while True:

        question = input(
            "\nAsk: "
        )

        result = ask_question(
            question
        )

        print("\nANSWER:\n")
        print(
            result["answer"]
        )

        print("\nSOURCES:\n")

        for source in (
            result["sources"]
        ):
            print(source)