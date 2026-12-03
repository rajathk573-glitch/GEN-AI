import ollama
messages=[ {"role": "system", "content": "You are a friendly assistant "}]
while True:
    s=input("You: ")
    if s=='"Bye"':
        break
    user_role={"role": "user", "content": s}
    messages.append(user_role)
    response=ollama.chat(model = "llama3.2:latest", messages=messages)
    print("AI: ",response.message.content)
    assistant_role={"role": "assistant", "content": response.message.content}
    messages.append(assistant_role)