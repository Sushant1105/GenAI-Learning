# Text Splitters in LangChain

## Introduction

Text Splitters in LangChain divide large documents into smaller chunks, making them easier to process, embed and retrieve in LLM applications.

They are an important part of the RAG (Retrieval-Augmented Generation) pipeline.

## Why Text Splitters?

- Divide large documents into manageable chunks.
- Avoid exceeding LLM context window limits.
- Improve retrieval of relevant information.
- Preserve context using chunk overlap.
- Prepare documents for embedding and vector storage.

## Types of Text Splitters

### 1. CharacterTextSplitter
Splits text based on a specified separator and chunk size.

### 2. RecursiveCharacterTextSplitter
Recursively splits text using a hierarchy of separators to preserve paragraphs and sentences as much as possible.

### 3. TokenTextSplitter
Splits text based on token counts rather than character counts.

## Important Parameters

- `chunk_size`: Maximum desired size of each chunk.
- `chunk_overlap`: Number of characters or tokens shared between consecutive chunks, depending on the splitter.
- `separators`: Separators used to divide text.
- `length_function`: Function used to measure chunk length.

## Important Methods

- `split_text()`: Splits a string into smaller text chunks.
- `split_documents()`: Splits LangChain Document objects while preserving metadata.

## Key Learnings

- Understanding document chunking.
- Working with chunk size and chunk overlap.
- Comparing different text-splitting strategies.
- Preparing documents for embedding and retrieval.

## Technologies Used

- Python
- LangChain
- LangChain Text Splitters

## Conclusion

Text Splitters help transform large documents into smaller, meaningful chunks, making information retrieval more effective in RAG applications.