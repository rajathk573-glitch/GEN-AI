from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_unstructured import UnstructuredLoader
loader=UnstructuredLoader(file_path="C:\\Users\\rajat\\Downloads\\kaveri-hospital-handbook.pdf")
docs=loader.load()
text_splitter = RecursiveCharacterTextSplitter(chunk_size=25, chunk_overlap=15)
texts = text_splitter.split_documents(docs)
print((texts[:5]))