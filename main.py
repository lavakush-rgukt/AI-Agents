from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_anthropic import ChatAnthropic
from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
load_dotenv()

# Import os to access environment variables
import os

groq_api_key = os.getenv("GROQ_API_KEY")
openai_api_key = os.getenv("OPENAI_API_KEY")    

#llm = ChatAnthropic(model="claude-3-5-sonnet-20241022")
#llm = ChatOpenAI(model="gpt-4o-2024-08-06")
llm = ChatGroq(model="openai/gpt-oss-120b", api_key=groq_api_key)
input_text = input("Enter a prompt: ")
response =llm.invoke(input_text)
print(response)