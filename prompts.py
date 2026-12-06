from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(
    model=os.getenv("GROQ_MODEL", "openai/gpt-oss-20b"),
    temperature=0
)

prompt = PromptTemplate.from_template(
    """
    You are an AI tutor.
    Explain {topic} to a beginner.
    Include one real-world example.
    """
)

formatted_prompt = prompt.format(
    topic="LLMs"
)

response = llm.invoke(formatted_prompt)

print(response.content)