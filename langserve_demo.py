from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv,find_dotenv
import os
from fastapi import FastAPI
from langserve import add_routes
import uvicorn

#load openai api key
_=load_dotenv(find_dotenv())
openai_api_key=os.environ("OPENAI_API_KEY")

#Intialize openai model

llm=ChatOpenAI(model="gpt-3.5-turbo-0125")

parser=StrOutputParser()

system_prompt="Translate the following into {language}:"

prompt_template=ChatPromptTemplate.from_messages([
    ('system',system_prompt),
    ('user','{text}')
])

chain= prompt_template | llm | parser

app=FastAPI(
    title="simpleTranslator",
    version="1.0",
    description="A simple api server using langchain api interface",
)

add_routes(
    app,
    chain,
    path="/chain",
)

if __name__ == "__main__":
    uvicorn.run(app,host="localhost",port=8000)