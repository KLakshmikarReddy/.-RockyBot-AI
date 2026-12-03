# RockyBot AI — News Research RAG Tool

> Repository starter scaffold. Add your own verified data sources, retrieval pipeline, and model integration before describing it as a finished RAG application.

## Overview
RockyBot AI is intended to ingest news/article content and let users ask questions grounded in the ingested material.

## Planned stack
- Python, Streamlit
- LangChain (optional orchestration layer)
- FAISS for vector similarity search
- An embedding model and an LLM provider

## Current repository status
This starter contains a Streamlit interface and a simple text-ingestion demonstration. It does **not** yet implement embeddings, FAISS retrieval, source citations, or LLM-based answers.

## Run locally
```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

## Suggested next milestones
1. Add URL/PDF/TXT document loaders.
2. Chunk documents and generate embeddings.
3. Persist and query a FAISS index.
4. Generate answers grounded in retrieved passages.
5. Display source titles/URLs and add evaluation tests.

## Configuration
Copy `.env.example` to `.env`. Never commit API keys or secrets.

## Resume accuracy
Do not claim FAISS, LangChain, citations, or LLM integration as implemented until those features are present and tested.
