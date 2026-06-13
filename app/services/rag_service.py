import os
import time
from groq import AsyncGroq
import logging
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from app.utils.prompt import SYSTEM_PROMPT
from app.services.reranker import (
    rerank_documents
)
from app.utils.download_vectorstore import (
    download_vectorstore
)
from src.config import (
    CHROMA_PATH,
    EMBEDDING_MODEL
)

load_dotenv()
logger = logging.getLogger(__name__)


client = AsyncGroq(
    api_key=os.getenv("GROQ_API_KEY")
)

embeddings = HuggingFaceEmbeddings(
    model_name=EMBEDDING_MODEL,
    encode_kwargs={
        "normalize_embeddings": True
    }
)

download_vectorstore()

db = Chroma(
    persist_directory=CHROMA_PATH,
    embedding_function=embeddings
)


def retrieve_context(
    question: str,
    k: int = 3
):

    try:
        start = time.time()

        retrieved_docs = db.similarity_search(
            question,
            k=10
        )
        print(
        f"Retrieval Time: {time.time() - start:.2f}s")

    except Exception as e:

        logger.exception(
            "Chroma retrieval failed"
        )

        raise RuntimeError(
            "Failed to retrieve documents."
        ) from e

    try:
        rerank_start = time.time()

        reranked_docs = rerank_documents(
            question,
            retrieved_docs,
            top_k=k
        )
        print(
    f"Rerank Time: {time.time() - rerank_start:.2f}s"
)

    except Exception as e:

        logger.exception(
            "Document reranking failed"
        )

        raise RuntimeError(
            "Failed to rerank documents."
        ) from e

    context = []
    sources = []

    for doc in reranked_docs:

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
            "tags":
                doc.metadata.get(
                    "tags"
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


async def ask_question(
    question: str
):

    context, sources = (
        retrieve_context(
            question
        )
    )
    print(len(context))
    USER_PROMPT = f"""
    Retrieved Context:

    {context}

    Question:

    {question}
    """
    try:
        llm_start = time.time()


        response = await client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        temperature=0,
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": USER_PROMPT
            }
        ]
    )
        print(
    f"LLM Time: {time.time() - llm_start:.2f}s"
)
    except Exception as e:

        logger.exception(
            "Groq API call failed"
        )

        raise RuntimeError(
            "Failed to generate answer."
        ) from e

    return {
        "answer":
            response.choices[0]
            .message.content,
        "sources":
            sources
    }