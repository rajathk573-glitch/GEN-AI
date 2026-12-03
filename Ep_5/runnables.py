from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

prompt_template=ChatPromptTemplate.from_messages([("system", "You are a friendly  {subject} tutor .Reply in 50 words with one real world example"), 
                                                  ("user", "{question}")])
prompt=prompt_template.invoke({"subject":"physics",
                               "question":"What is gravity"})
model = "llama3.2:latest"
llm = ChatOllama(model=model)

response=llm.invoke(prompt)
parser=StrOutputParser()
response=parser.invoke(response)
print(response)