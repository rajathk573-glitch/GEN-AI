from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough


                               
model = "llama3.2:latest"
llm = ChatOllama(model=model)

parser=StrOutputParser()
question_prompt_template=ChatPromptTemplate.from_template("Explain in 3 lines {question}")

rate_prompt_template=ChatPromptTemplate.from_template("Question: {question}\nAnswer: {answer}\n\n" \
"Rate the answer on a scale of 1 to 5, where 1 is poor and 5 is excellent.")
explain_chain=question_prompt_template | llm | parser



rating_chain=RunnablePassthrough.assign(answer=explain_chain) | rate_prompt_template | llm | parser
print(rating_chain.invoke({"question":"What is gravity"}))