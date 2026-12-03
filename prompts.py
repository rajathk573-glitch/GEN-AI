import ollama
#role
roles = "You are a  wildlife travel writer for south india travel blog. "
#task
user_role_content_v1="Write a intoduction to karnataka wildlife travel blog in 100 words"
#constaints
user_role_content_v2="Audeience: Wildlife enthusiasts, travelers, and nature lovers. Style: Engaging, informative, and descriptive. Tone: Enthusiastic, inspiring, and adventurous. Format: Blog post with headings and subheadings. Examples: Include anecdotes, personal experiences, and vivid descriptions of wildlife encounters."

#format
user_role_content_v3="Write a intoduction to karnataka wildlife travel blog in 100 words. format: give in bullets"

#examples
mesages=[
    {"role": "system", "content": roles},{"role": "user", "content": user_role_content_v3}]
response=ollama.chat(model = "llama3.2:latest", messages=mesages)
print(response.message.content)