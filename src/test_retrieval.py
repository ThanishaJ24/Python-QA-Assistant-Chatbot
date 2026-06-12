from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

from config import (
    CHROMA_PATH,
    EMBEDDING_MODEL
)

print("Loading embedding model...")

embeddings = HuggingFaceEmbeddings(
    model_name=EMBEDDING_MODEL,
    encode_kwargs={
        "normalize_embeddings": True
    }
)

print("Loading vector database...")

db = Chroma(
    persist_directory=CHROMA_PATH,
    embedding_function=embeddings
)

test_queries = [
    "How can I reverse a list in python?",
    "What is list comprehension?",
    "Difference between tuple and list",
    "How do generators work?",
    "How can I read a csv file using pandas?",
    "What is the difference between append and extend?",
    "How do decorators work in python?",
    "How can I sort a dictionary by value?"
]

for query in test_queries:

    print("\n" + "#" * 100)
    print(f"QUERY: {query}")
    print("#" * 100)

    results = db.similarity_search_with_score(
        query,
        k=3
    )

    for rank, (doc, score) in enumerate(results, start=1):

        print("\n" + "=" * 100)
        print(f"RESULT {rank}")
        print("=" * 100)

        print(f"Similarity Score: {score:.4f}")

        print("\nQuestion ID:")
        print(doc.metadata.get("question_id"))

        print("\nTitle:")
        print(doc.metadata.get("title"))

        print("\nTags:")
        print(doc.metadata.get("tags"))

        print("\nAnswer Score:")
        print(doc.metadata.get("answer_score"))

        print("\nContent Preview:")
        print(doc.page_content[:1200])

        print("\n" + "-" * 100)