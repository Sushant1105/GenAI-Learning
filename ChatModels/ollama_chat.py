from langchain_ollama import ChatOllama


model = ChatOllama(
    model="llama3.2:1b",
    temperature=0.5,
    num_predict=200
)

result = model.invoke("What is Generative AI? Explain with an example.")

print(result.content)