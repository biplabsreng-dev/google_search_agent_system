from dotenv import load_dotenv

load_dotenv()

from langchain_groq import ChatGroq
from langchain_community.utilities import GoogleSerperAPIWrapper
from langchain.agents import create_agent

search = GoogleSerperAPIWrapper()

llm = ChatGroq(model="openai/gpt-oss-20b")

tools = [search.run]

system_prompt = "You are a assistant and can search on google for user queries"

agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=system_prompt
)
while True:
    query = input("User: ")
    
    if query == "quit":
        break
     
    res = agent.invoke({"messages":[
        {"role":"user", "content":query}
    ]})

    answers = res["messages"][-1].content
    print(answers)