# Chains in LangChain

## Introduction

Chains in LangChain allow us to combine multiple components and operations into a single workflow. They help build applications by connecting prompts, language models and output parsers.

## Types of Chains

### 1. Basic Chain
Connects components such as prompts and LLMs to process input and generate output.

### 2. Sequential Chain
Executes multiple chains one after another. The output of one step becomes the input of the next step.

### 3. Parallel Chain
Executes multiple operations simultaneously using the same input, producing multiple outputs.

### 4. Conditional Chain
Uses conditions to decide which chain or operation should execute based on the input.

## Key Learnings

- Combining prompts, LLMs and output parsers.
- Building multi-step workflows.
- Understanding sequential and parallel execution.
- Implementing conditional logic in LLM applications.

## Technologies Used

- Python
- LangChain
- LLM APIs

## Conclusion

Chains help organise individual LangChain components into reusable workflows and make it easier to build complex LLM applications.