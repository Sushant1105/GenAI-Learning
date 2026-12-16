# Vector Stores in LangChain

## Introduction

Vector Stores are used to store and manage vector embeddings of documents. They allow applications to search for semantically similar content based on the meaning of a query rather than exact keyword matching.

They are an essential component of Retrieval-Augmented Generation (RAG) applications.

## Why Vector Stores?

- Store document embeddings efficiently.
- Perform similarity searches.
- Retrieve relevant information based on semantic meaning.
- Support scalable information retrieval in LLM applications.

## How Vector Stores Work

1. Documents are loaded using Document Loaders.
2. Documents are divided into smaller chunks using Text Splitters.
3. Embedding models convert chunks into numerical vectors.
4. Vector Stores store embeddings along with document content and metadata.
5. Similarity search retrieves relevant documents for a given query.

## Common Vector Stores

### 1. Chroma
- An open-source vector database.
- Supports storing and retrieving document embeddings.
- Useful for building local RAG applications.

### 2. FAISS
- A vector similarity search library developed by Meta.
- Efficiently performs similarity searches over vector collections.
- Useful for fast nearest-neighbor search.

## Important Operations

- `add_documents()` – Adds documents to a vector store.
- `similarity_search()` – Retrieves documents similar to a query.
- `similarity_search_with_score()` – Retrieves documents along with similarity scores.
- `as_retriever()` – Converts a vector store into a retriever interface.

## Key Learnings

- Understanding vector embeddings and vector storage.
- Working with Chroma and FAISS.
- Performing semantic similarity searches.
- Retrieving relevant documents using natural language queries.
- Understanding the role of vector stores in RAG.

## Technologies Used

- Python
- LangChain
- ChromaDB
- FAISS
- Embedding Models

## Conclusion

Vector Stores make it possible to efficiently store and retrieve semantically relevant information, forming an important foundation for building RAG-powered applications.