from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence

prompt_template=ChatPromptTemplate.from_messages([("system", "You are a friendly  {subject} tutor .Reply in 50 words with one real world example"), 
                                                  ("user", "{question}")])

                               
model = "llama3.2:latest"
llm = ChatOllama(model=model)

parser=StrOutputParser()
#chain=prompt_template | llm | parser
chain=RunnableSequence(prompt_template,llm,parser)
for chunk in chain.stream({"subject":"physics",
                       "question":"What is gravity"}):
    print(chunk,end="",flush=True)