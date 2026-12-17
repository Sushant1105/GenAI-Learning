# Retrievers in LangChain

## Introduction

Retrievers in LangChain are components that fetch relevant documents based on a user query.

They provide a standard interface for retrieving information from different data sources and are an important part of Retrieval-Augmented Generation (RAG) applications.

## Why Retrievers?

- Retrieve relevant documents based on user queries.
- Connect LLM applications with external knowledge sources.
- Perform semantic search.
- Provide relevant context to LLMs.
- Support different retrieval strategies.

## Types of Retrievers

### 1. Vector Store Retriever
Uses a vector store to retrieve documents based on similarity between query embeddings and document embeddings.

### 2. Similarity Search Retriever
Retrieves documents that are most similar to the given query based on vector similarity.

### 3. MMR Retriever (Maximum Marginal Relevance)
Balances relevance and diversity when retrieving documents, helping reduce repetitive results.

## Important Methods

- `as_retriever()` – Converts a vector store into a retriever.
- `invoke()` – Retrieves documents for a given query.
- `get_relevant_documents()` – Older retrieval interface, replaced by `invoke()` in modern LangChain versions.

## Important Concepts

- Similarity search
- Search parameters such as `k`
- MMR search strategy
- Retrieval of relevant document chunks
- Document metadata

## Key Learnings

- Understanding how retrievers work.
- Connecting vector stores with retrievers.
- Fetching relevant documents using queries.
- Comparing similarity search and MMR.
- Understanding the role of retrievers in RAG.

## Technologies Used

- Python
- LangChain
- Chroma
- FAISS
- Embedding Models

## Conclusion

Retrievers act as the information retrieval layer in RAG applications. They fetch relevant documents and provide context that can be passed to an LLM to generate informed responses.