import json

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

from config import (
    CHROMA_PATH,
    EMBEDDING_MODEL,
    CHUNK_SIZE,
    CHUNK_OVERLAP,
    MAX_DOCS
)

print("Loading cleaned documents...")

documents = []

with open(
    "data/clean_documents.jsonl",
    "r",
    encoding="utf-8"
) as f:

    for idx, line in enumerate(f):

        if MAX_DOCS and idx >= MAX_DOCS:
            break

        item = json.loads(line)

        text = f"""
Question Title:
{item['title']}

Question:
{item['question']}

Tags:
{", ".join(str(tag) for tag in item['tags'] if tag)}
Best Answer:
{item['answer']}
"""
        clean_tags = [
            str(tag)
            for tag in item.get("tags", [])
            if tag and str(tag) != "nan"
            ]

        doc = Document(
            page_content=text,
            
            metadata={
                "question_id": item["question_id"],
                "title": item["title"],
                "tags": ",".join(clean_tags),
                "answer_score": item["answer_score"]
            }
        )

        documents.append(doc)

        if idx % 5000 == 0:
            print(f"Loaded {idx:,} documents")

print(
    f"\nLoaded {len(documents):,} documents"
)

# --------------------------------------------------
# Chunking
# --------------------------------------------------

print("\nChunking documents...")

splitter = RecursiveCharacterTextSplitter(
    chunk_size=CHUNK_SIZE,
    chunk_overlap=CHUNK_OVERLAP
)

chunks = splitter.split_documents(
    documents
)

print(
    f"Generated {len(chunks):,} chunks"
)

# --------------------------------------------------
# Embeddings
# --------------------------------------------------

print(
    f"\nLoading embedding model:"
    f" {EMBEDDING_MODEL}"
)

embeddings = HuggingFaceEmbeddings(
    model_name=EMBEDDING_MODEL,
    encode_kwargs={
        "normalize_embeddings": True
    }
)

# --------------------------------------------------
# ChromaDB
# --------------------------------------------------

print("\nCreating ChromaDB...")

db = Chroma(
    persist_directory=CHROMA_PATH,
    embedding_function=embeddings
)

batch_size = 500

for i in range(0, len(chunks), batch_size):

    batch = chunks[i:i + batch_size]

    print(
        f"Adding batch "
        f"{i//batch_size + 1}/"
        f"{(len(chunks) + batch_size - 1)//batch_size}"
    )

    db.add_documents(batch)

print("\nVector database created!")


print(
    f"Saved to: {CHROMA_PATH}"
)

print(
    f"Documents indexed: {len(documents):,}"
)

print(
    f"Chunks indexed: {len(chunks):,}"
)