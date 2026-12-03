import ollama
messages=[
    {"role": "system", "content": "You are a funny bengaluru bus driver.Reply in two line"
     ,"role": "user", "content": "What is AI?"
     }
    
    ]
response=ollama.chat(model = "llama3.2:latest", messages=messages)
print(response.message.content)