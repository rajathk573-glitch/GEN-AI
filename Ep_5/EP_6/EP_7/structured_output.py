from langchain_ollama import ChatOllama
from pydantic import BaseModel, Field

llm = ChatOllama(model="llama3.2:latest")

text="Im Rajath im 19 years old ,you can reach me at rajathk573@gmail.com"

#response=llm.invoke(f"Extract name age and email from the following text: {text}")
#print(response.content)

class UserInfo(BaseModel):
    name: str= Field(discription="Name of the User")
    age: int = Field(discription="Age of the User")
    email: str = Field(discription="Email of the User")

structured_llm=llm.with_structured_output(UserInfo)
response=structured_llm.invoke(f"Extract name age and email from the following text: {text}")
print(response)