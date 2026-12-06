from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv  
import os

from torch import embedding
load_dotenv()

embedding = OpenAIEmbeddings(model='text-embedding-3-large', openai_api_key=os.getenv("OPENAI_API_KEY"))

documents=[
    "MH is the best state in India",
    "Pune is the best city in India",
    "Mumbai is the best city in India",
    ]

result=embedding.embed_documents(documents)
print(str(result))