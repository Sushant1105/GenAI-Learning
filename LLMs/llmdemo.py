from langchain import ChatGroq
from dotenv import load_dotenv
load_dotenv()
model = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=1.0,
    max_completion_tokens=100
)

result=model.invoke("Who is CM of Maharashtra")
print(result.content)