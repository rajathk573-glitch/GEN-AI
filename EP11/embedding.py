from langchain_ollama import OllamaEmbeddings
docs=["Hello, my dog is cute","Hello, my cat is cute",
" What is the weather like today?","I love programming in Python","Python is a great programming language"]
embedding_model = OllamaEmbeddings(model="embeddinggemma-2:740m")
vector_embeddings = embedding_model.embed_documents(docs)
print(vector_embeddings)