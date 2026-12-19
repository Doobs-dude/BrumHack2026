from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-lite",
    temperature=0.1,
    max_tokens=None,
    timeout=None,
    max_retries=2,
)

from langchain.tools import tool
from pydantic import BaseModel
from typing import Literal

class Truth(BaseModel):
    truthiness: Literal["true", "mixed", "false"]

#@tool(description="Search the web to determine whether the statement is true, false, or of mixed factuality")
#def search_truth(statement: str) -> str:
#    return f""

from typing import List
import wikipedia
# from langchain_community.retrievers import WikipediaRetriever
# retriever = WikipediaRetriever()






from langchain.agents import create_agent

# tools = [find_info]
tools = []
system_prompt = "You identify and correct misinformation, providing explanations and evidence (links to sources)."
agent = create_agent(
    model=model,
    tools=tools,
    system_prompt=system_prompt
    )

from langchain.messages import HumanMessage

messages = [
#    (
#        "system",
#        "You correct false information, providing evidence with links to scientific sources where possible.",
#    ),
    (
        "user",
        "The earth is an oblate spheroid"
    ),
]

'''
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

prompt_template = ChatPromptTemplate.from_messages([
    ("system", "You check whether a statement is true, false, or mixed in factuality, and provide information and sources about the topic."),
    ("user", "Explain {topic} in one sentence for a beginner.")
])

chain = prompt_template | agent | StrOutputParser()
'''


ai_msg = agent.invoke({"messages": [{"role": "user", "content": "the earth is flat"}]})
print(ai_msg)
print(ai_msg.content)
