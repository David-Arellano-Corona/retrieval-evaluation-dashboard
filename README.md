# Learning POC #2 — Retrieval Evaluation Dashboard

This project is a learning POC focused on evaluating Retrieval pipelines using real information retrieval metrics.

This POC does not implement RAG yet.  
The goal is to understand how to measure whether a retriever is good before connecting it to an LLM.

## Objective

Evaluate an in-memory semantic retrieval system using:

- Recall@K
- Precision@K
- Hit Rate@K
- MRR@K
- NDCG@K
- MAP@K

## Tech Stack

- Python
- Sentence Transformers
- all-MiniLM-L6-v2
- NumPy
- Pandas

## Architecture

```text
Dataset
  ↓
In-Memory Retriever
  ↓
Cosine Similarity Ranking
  ↓
Retrieval Evaluator
  ↓
Metrics Dashboard
  ↓
Automatic Diagnostics