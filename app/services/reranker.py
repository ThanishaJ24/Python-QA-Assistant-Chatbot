import os
import cohere

from dotenv import load_dotenv

load_dotenv()

co = cohere.ClientV2(
    api_key=os.getenv("COHERE_API_KEY")
)


def rerank_documents(
    query,
    docs,
    top_k=3
):

    if not docs:
        return []

    documents = [
        doc.page_content
        for doc in docs
    ]

    response = co.rerank(
        model="rerank-v3.5",
        query=query,
        documents=documents,
        top_n=top_k
    )

    reranked_docs = []

    for result in response.results:

        reranked_docs.append(
            docs[result.index]
        )

    return reranked_docs