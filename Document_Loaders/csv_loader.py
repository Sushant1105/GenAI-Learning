from langchain_community.document_loaders import CSVLoader
from streamlit import code

# Actual csv file is not present, we are just writing code
loader = CSVLoader(file_path='Social_Network_Ads.csv')

docs = loader.load()

print(len(docs))
print(docs[1])