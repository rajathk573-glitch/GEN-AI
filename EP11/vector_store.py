from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
docs=["Hello, my dog is cute","Hello, my cat is cute",
" What is the weather like today?","I love programming in Python","Python is a great programming language"]

embedding_model = OllamaEmbeddings(model="embeddinggemma-2:740m")
vector_store = Chroma.from_texts(texts=docs, embedding=embedding_model, persist_directory="./embeddings")

similar_texts = vector_store.similarity_search("What is the weather like today?", k=2)
print(similar_texts[0].page_content)