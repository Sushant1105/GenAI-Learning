from langchain_groq import ChatGroq
from dotenv import load_dotenv
from typing import TypedDict,Annotated,Optional

load_dotenv()       

# LLM
model = ChatGroq(model="openai/gpt-oss-120b",temperature=1.0,max_completion_tokens=50)
result=model.invoke("Who is the political party leader of MNS in Maharashtra?")
print(result.content)