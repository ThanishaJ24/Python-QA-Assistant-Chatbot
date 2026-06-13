# Python Q&A Assistant using RAG

## Overview

This project is an AI-powered Python Question Answering Assistant built using Retrieval-Augmented Generation (RAG). The system answers Python-related questions by retrieving relevant Stack Overflow discussions and generating grounded responses using a Large Language Model.

The application is exposed through a FastAPI backend and deployed publicly on AWS EC2.

---

## Problem Statement

Develop a Python Programming Q&A Assistant capable of answering Python-related queries accurately using the provided Stack Overflow Python Questions & Answers dataset.

---

## Architecture

User Question

↓

FastAPI API

↓

ChromaDB Vector Store

↓

Cohere Reranker

↓

Groq Llama 3.3 70B

↓

Grounded Answer

---

## Technology Stack

* FastAPI
* LangChain
* ChromaDB
* Sentence Transformers
* Cohere Rerank
* Groq Llama 3.3 70B
* AWS EC2
* AWS S3

---

## Dataset

Dataset Used:

Stack Overflow Python Questions & Answers Dataset

Source:
https://www.kaggle.com/datasets/stackoverflow/pythonquestions

---

## Model Selection

### Embedding Model

**all-MiniLM-L6-v2**

Reasons:

* Lightweight and fast
* Produces high-quality semantic embeddings
* Suitable for deployment on limited infrastructure
* Widely used in production RAG systems

---

### Vector Database

**ChromaDB**

Reasons:

* Open-source and lightweight
* Easy local deployment
* Fast similarity search
* Suitable for medium-sized datasets

---

### Reranker

**Cohere Rerank API**

Reasons:

* Improves retrieval quality by reordering retrieved documents
* Better relevance compared to pure vector similarity
* API-based approach avoids additional infrastructure overhead

---

### LLM

**Llama 3.3 70B Versatile (Groq)**

Reasons:

* Strong reasoning capabilities
* Low latency inference through Groq
* Cost-effective compared to larger hosted models
* Generates grounded answers using retrieved context

---

## Why Only 10,000 Documents?

The original dataset contains a large number of records. For this assessment, only the top 10,000 high-quality question-answer pairs were indexed.

Reasons:

* Faster vector store creation
* Reduced storage requirements
* Lower deployment complexity
* Faster retrieval latency
* Suitable for assessment constraints and limited cloud resources


---

## Retrieval Pipeline

1. User submits a question.
2. Question is converted into embeddings.
3. ChromaDB retrieves top relevant documents.
4. Cohere Rerank improves document ordering.
5. Top-ranked context is sent to Groq Llama 3.3 70B.
6. Grounded response is returned.

---

## API Endpoints

### Health Check

GET /health

Returns service status.

### Ask Question

POST /ask

Request:

```json
{
  "question": "What is the difference between list and tuple in Python?"
}
```

Response:

```json
{
  "answer": "...",
  "sources": [...]
}
```

---

## Deployment

### Backend

AWS EC2

### Vector Store Storage

AWS S3

The vector database is stored in Amazon S3 and automatically downloaded during application startup.

---

## Setup

### Clone Repository

```bash
git clone <repository-url>
cd Python-QA-Assistant-Chatbot
```

### Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Environment Variables

`.env` file includes below API keys:

```env
GROQ_API_KEY=your_key
COHERE_API_KEY=your_key
```

### Run Application

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

---

## Live Deployment

Swagger UI:

http://15.206.210.126:8000/docs

---

## Future Improvements

* Hybrid Search (BM25 + Vector Search)
* LangSmith Evaluation
* Query Expansion
* Caching Layer (Redis)
* Managed Vector Database
* Autoscaling for High Traffic
* Conversation Memory Support

---

## Author

Thanisha J
thanishaj24@gmail.com
