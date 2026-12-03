import ollama
response=ollama.generate(model = "llama3.2:latest", prompt= "Write a short poem")
print(response.response)