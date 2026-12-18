# Retrieval-Augmented Generation (RAG)

## What is RAG?

Retrieval-Augmented Generation (RAG) is a technique that enhances Large Language Models (LLMs) by providing relevant external information before generating a response.

Instead of relying only on knowledge learned during training, an LLM retrieves relevant information from external documents or knowledge sources to generate more accurate and context-aware answers.

## Why RAG?

- Provides access to external and private knowledge.
- Helps reduce hallucinations by grounding responses in retrieved context.
- Allows LLMs to work with updated information.
- Enables question answering over custom documents and datasets.

## RAG Architecture

RAG consists of two major stages:

### 1. Indexing Pipeline

- Document Loading
- Text Splitting and Chunking
- Embedding Generation
- Vector Store Creation

### 2. Retrieval and Generation Pipeline

- User Query
- Query Embedding
- Similarity Search
- Relevant Context Retrieval
- Context + Query Prompting
- LLM Response Generation

## Technologies

- Python
- LangChain
- Ollama
- Large Language Models (LLMs)
- Embedding Models
- Vector Databases

## Key Concepts

- Traditional LLM vs RAG
- Knowledge Cutoff
- Retrieval-Augmented Generation
- Indexing and Retrieval
- Context Grounding
- Hallucination Reduction

## Learning Goal

Build a PDF Question Answering System using RAG, LangChain, Ollama, embeddings, and a vector database.