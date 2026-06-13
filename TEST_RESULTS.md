# API Testing Results

## Overview

The Python Q&A Assistant was tested using multiple Python-related questions covering fundamental concepts, language features, libraries, and development practices.

The objective was to evaluate:

* Retrieval quality
* Answer relevance
* Source grounding
* Response consistency
* API reliability

---

## Test Environment

* Backend: FastAPI
* Vector Database: ChromaDB
* Embedding Model: all-MiniLM-L6-v2
* Reranker: Cohere Rerank
* LLM: Llama 3.3 70B (Groq)
* Deployment: AWS EC2

---

## Test Cases

### Test Case 1

**Question**

What are decorators used for in Python?

[test1](test_results/q1.png)

**Status**

✅ Passed

---

### Test Case 2

**Question**

What is NumPy?

[test2](test_results/q2.png)

**Status**

✅ Passed

---

### Test Case 3

**Question**

How can I use Python logging in an application?

[test3](test_results/q3.png)

**Status**

✅ Passed

---

### Test Case 4

**Question**

How are Python decorators different from closures?

[test4](test_results/q4.png)

**Status**

✅ Passed

---

### Test Case 5

**Question**

How can I run Python before a long-running shell command?

[test1](test_results/q5.png)

**Status**

✅ Passed

---

### Test Case 6

**Question**

How to write a palindrome code in python ?

[test6](test_results/q6.png)

**Status**

✅ Passed

---

### Test Case 7 (EDGE CASES)

**Question**

How are you built?

[test7](test_results/q7.png)

**Status**

✅ Passed

---

### Test Case 8

**Question**

Who is the president of US?

[test8](test_results/q8.png)

**Status**

✅ Passed

---

## Observations

### Strengths

* Fast retrieval and response generation.
* Accurate answers for common Python concepts.
* Source-grounded responses reduce hallucinations.
* Reranking significantly improves retrieval relevance.
* Consistent API performance across tested queries.

### Limitations

* Responses are limited by the indexed dataset.
* Some niche or highly specialized queries may retrieve less relevant context.
* No conversational memory between requests.
* Dataset subset contains only the selected indexed documents.

---

## Future Improvements

* Hybrid Search (BM25 + Vector Search)
* Query Expansion
* LangSmith Evaluation
* Response Caching
* Larger Indexed Dataset
* Conversation Memory
* Managed Vector Database for Production

---

## Summary

The system successfully answered Python-related questions using a Retrieval-Augmented Generation pipeline and demonstrated stable API behavior during testing.
