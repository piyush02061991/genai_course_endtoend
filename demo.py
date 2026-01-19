import os
from dotenv import load_dotenv, find_dotenv

_ = load_dotenv(find_dotenv())  # load variables from .env file

# Option 1: Raises KeyError if variable not found
openai_api_key = os.environ["OPENAI_API_KEY"]

#completion model
from langchain_openai import OpenAI
llmModel=OpenAI()

response=llmModel.invoke("Tell me one joke about cats.")
print(response)

#for streaming response
for chunk in llmModel.stream("Tell me one joke about dogs."):
    print(chunk, end='',flush=True)