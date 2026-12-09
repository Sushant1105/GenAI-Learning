from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()

model=ChatGroq(
    model="openai/gpt-oss-120b",
)

chat_history=[
    SystemMessage(content="You are a helpful assistant."),

]

while True:
    user_input=input('You: ')
    chat_history.append(HumanMessage(content=user_input))
    if user_input == 'exit':
        break;
    result=model.invoke(chat_history)
    chat_history.append(AIMessage(content=result.content))
    print("Ai: ",result.content)        
    # it does not store info about previous chat --- in short Gajani so we create chat_history
    
# print(chat_history)      #for chat history with aimsg or system msg or humanmsg