from langchain_unstructured import UnstructuredLoader
loader=UnstructuredLoader(file_path="C:\\Users\\rajat\\Downloads\\kaveri-hospital-handbook.pdf")
docs=loader.load()

print(docs[-1])