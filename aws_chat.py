from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

api_key = os.getenv("aws_api_key")
llm = ChatOpenAI(model="moonshotai.kimi-k3", base_url="https://478478097489-yesqsi3u.ap-southeast-2.console.aws.amazon.com/bedrock/home?region=ap-southeast-2#/model-catalog/serverless/moonshotai.kimi-k3", api_key=api_key)

print(llm.invoke("Hi How are you?").content)