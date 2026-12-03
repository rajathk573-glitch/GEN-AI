import ollama
from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage
messages=[ SystemMessage("You are a friendly assistant.")]
model = "llama3.2:latest"
llm = ChatOllama(model=model)
while True:
    s=input("You: ")
    if s.lower()=='bye':
        break
    human_message=HumanMessage(s)
    messages.append(human_message)
    response =llm.invoke(messages)
    print("AI: ",response.content)
    messages.append(SystemMessage(response.content))
