# Runnables in LangChain

## Introduction

Runnables are a core building block of LangChain that allow us to connect and execute different components, such as prompts, language models and output parsers, in a unified way.

They provide a standard interface for building and managing LLM workflows.

## Why Runnables?

- Connect different LangChain components.
- Build reusable workflows.
- Execute multiple operations sequentially or in parallel.
- Support synchronous and asynchronous execution.
- Make LLM applications modular and flexible.

## Types of Runnables

### 1. RunnableSequence
Executes multiple Runnables one after another. The output of one component becomes the input of the next component.

### 2. RunnableParallel
Executes multiple Runnables simultaneously using the same input and returns their results together.

### 3. RunnableLambda
Converts a Python function into a Runnable, allowing custom logic to be included in a LangChain workflow.

### 4. RunnableBranch
Executes a particular Runnable based on conditions, allowing conditional workflows.

## Important Concepts

- `invoke()` – Executes a Runnable with a single input.
- `batch()` – Executes a Runnable on multiple inputs.
- `stream()` – Returns output progressively as it is generated.
- LCEL (LangChain Expression Language) – A declarative way to compose Runnables using the `|` operator.

## Key Learnings

- Understanding the Runnable interface.
- Connecting prompts, LLMs and output parsers.
- Building sequential and parallel workflows.
- Integrating custom Python functions.
- Understanding LCEL and Runnable execution methods.

## Technologies Used

- Python
- LangChain
- LangChain Core
- LLM APIs

## Conclusion

Runnables provide the foundation for composing flexible and reusable LLM workflows in LangChain.