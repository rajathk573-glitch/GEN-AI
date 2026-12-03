from langchain_ollama import ChatOllama
from pydantic import BaseModel, Field

llm = ChatOllama(model="llama3.2:latest")

class Book(BaseModel):
    title: str = Field(description="Title of the Book")
    author: str = Field(description="Author of the Book")
    publication_year: int = Field(description="Publication Year of the Book")

#structured_llm = llm.with_structured_output(Book)


#response = structured_llm.invoke("Suggest 3 book you like!")

#print(response)
class BookList(BaseModel):
    books: list[Book] = Field(description="List of Books")

structured_llm = llm.with_structured_output(BookList)
response = structured_llm.invoke("Suggest 3 books you like!")
print(response.books)
