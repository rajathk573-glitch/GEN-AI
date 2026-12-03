from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage
messages = [SystemMessage("You are a funny bengaluru auto driver .Reply in one line"),
             HumanMessage("What is AI")]
model = "llama3.2:latest"
llm = ChatOllama(model=model)
response =llm.invoke(messages)
print(response.content)