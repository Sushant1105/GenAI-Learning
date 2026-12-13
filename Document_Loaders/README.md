# Document Loaders in LangChain

## Introduction

Document Loaders in LangChain are used to load data from different sources and convert it into a standard Document format.

A Document generally contains:
- `page_content`: The actual text content.
- `metadata`: Additional information about the document, such as its source or page number.

## Why Document Loaders?

- Load data from different file formats and sources.
- Convert external data into LangChain Document objects.
- Prepare documents for text splitting and embedding.
- Support building RAG applications.

## Types of Document Loaders

### 1. TextLoader
Loads text data from `.txt` files.

### 2. PyPDFLoader
Loads content from PDF files, generally separating content by pages.

### 3. CSVLoader
Loads data from CSV files.

### 4. WebBaseLoader
Loads and extracts content from web pages.

## Important Methods

- `load()` – Loads documents into memory.
- `lazy_load()` – Loads documents lazily, one at a time.

## Key Learnings

- Loading data from different sources.
- Understanding LangChain Document objects.
- Working with page content and metadata.
- Preparing documents for downstream RAG workflows.

## Technologies Used

- Python
- LangChain
- LangChain Community

## Conclusion

Document Loaders are an important first step in data ingestion for LangChain applications, especially when building RAG pipelines.