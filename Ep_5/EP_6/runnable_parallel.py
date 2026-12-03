from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel



                               
model = "llama3.2:latest"
llm = ChatOllama(model=model)
parser=StrOutputParser()

article="Diwali, or Deepavali, is the vibrant Festival of Lights celebrated annually to symbolize the triumph of " \
"good over evil, light over darkness, and knowledge over ignorance."

#LCEL
chain_1=ChatPromptTemplate.from_template("Summarize the following article in 50 words: {text}") | llm | parser
chain_2=ChatPromptTemplate.from_template("List 5 key points from the following article: {text}") | llm | parser
chain_3=ChatPromptTemplate.from_template("Give one quiz about: {text}") | llm | parser

parallel=RunnableParallel(explain=chain_1, key_points=chain_2, quiz=chain_3)

results=parallel.invoke({"text":article})
print(results)


