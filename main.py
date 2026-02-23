import os
from typing import List
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_groq import ChatGroq
from langchain.agents import create_agent
from tools import tools 
load_dotenv()

# 1. Define Structured Output Schema
class ResearchOption(BaseModel):
    topic: str = Field(description="The subject being researched")
    summary: str = Field(description="A concise summary of findings")
    sources: List[str] = Field(description="List of URL or book sources")
    tools_used: List[str] = Field(description="Tools utilized during research")

# 2. Initialize Model (v1.0 uses 'model' consistently)
llm = ChatGroq(
    model="llama-3.3-70b-versatile", 
    api_key=os.getenv("GROQ_API_KEY")
)
 

# 3. Create the Agent (Unified v1.0 API)
# 'system_prompt' replaces 'prompt' for static strings
agent = create_agent(
    model=llm,
    tools=tools, # Add tools like DuckDuckGoSearch here if needed
    system_prompt="You are a professional researcher. Provide structured data.",
    response_format=ResearchOption # <--- Pydantic model is integrated here
)

# 4. Invoke the Agent
input_text = input("Enter a research topic: ")
result = agent.invoke({
    "messages": [
        {"role": "user", "content": f"Research the following: {input_text}"}
    ]
})

print("\nStructured Research Output:")
print(f"Topic: {result}")

# 5. Access Structured Data
# In v1.0, the structured result is in the 'structured_response' key
#research_data = result.get("structured_response")

# if research_data:
#     print(f"\nTopic: {research_data.topic}")
#     print(f"Summary: {research_data.summary}")
#     print(f"Sources: {', '.join(research_data.sources)}")