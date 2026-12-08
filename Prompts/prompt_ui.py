
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import streamlit as st
import json
from langchain_core.prompts import PromptTemplate

load_dotenv()

model = ChatGroq(
     model="openai/gpt-oss-120b",
    temperature=0.7
)

st.header('Research Tool')

paper_input = st.selectbox(
    'Select Research Paper',
    ['Attention Is All You Need', 'BERT', 'GPT']
)

style_input = st.selectbox(
    'Select Explanation Style',
    ['Beginner-Friendly', 'Technical', 'Mathematical']
)

length_input = st.selectbox(
    'Select Explanation Length',
    ['Short', 'Medium', 'Long']
)

with open('template.json', 'r') as file:
    prompt_data = json.load(file)

template = PromptTemplate(
    input_variables=prompt_data['input_variables'],
    template=prompt_data['template'],
    template_format=prompt_data['template_format']
)

if st.button('Summarize'):
    with st.spinner('Generating summary...'):
        chain = template | model

        result = chain.invoke({
            'paper_input': paper_input,
            'style_input': style_input,
            'length_input': length_input
        })

        st.subheader('Research Paper Summary')
        st.write(result.content)
