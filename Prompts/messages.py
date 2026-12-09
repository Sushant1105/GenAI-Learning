from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()

model = ChatGroq(
    model="openai/gpt-oss-120b",
)

# SystemMessage-that message sent at starting like consider you are senior swe
# HumanMessage-msg sent to llm
# ai message-reply of humanmsg

messages = [
    SystemMessage(content="You are a helpful assistant."),
    HumanMessage(content="Tell me about Langchain"),
]
result=model.invoke(messages)
messages.append(AIMessage(content=result.content))

print(messages)