from langchain_community.document_loaders import PyPDFLoader

# actual pdf in not present ,we are just writing code
loader = PyPDFLoader('dl-curriculum.pdf')

docs = loader.load()

print(len(docs))

print(docs[0].page_content)
print(docs[1].metadata)