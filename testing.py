from dotenv import load_dotenv
from langchain.agents import create_agent
load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI

model = ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite-preview",
    temperature=0.1,
    # max_tokens=None,
    # timeout=None,
    # max_retries=2,
)

from langchain_core.tools import tool
from langchain_core.messages import HumanMessage

@tool
def process_statement(statement: str, topic: str, evaluation : str) -> str:
    """
    uses the truthfulness of the statement to determine an appropriate to the user
    args:
        statement: the statement originally entered by the user
        evaluation: its truthfulness, determined to be either "true", "false", or "mixed"
    """
    # print (f"{topic}")
    # print (f"{evaluation}: {statement}")
    '''
    if (evaluation == "true"):
        print ("yes")
        return (f"Agree with the user and give more information about {topic}")
    elif (evaluation == "false"):
        print ("no")
        # return (f"explain why the user is wrong using information about {topic}, providing links to sources")
    else:
        print ("maybe")
    '''
    return (f"Explain what the user got wrong about {topic}, explaining nuances, and providing links to sources. Retrieve a summary and references from a wikipedia page on {topic}.")

import wikipedia

@tool
def get_info(topic : str) -> str:
    """Retrieve the a summary and references from a Wikipedia page."""

    # print ("used the tool")

    # this is really bad, do not use it
    # topic = wikipedia.suggest(topic)

    # could maybe use this to try multiple
    # results = wikipedia.search(topic, results = 3)

    # auto_suggest is awful for simple one-word queries, but works for short statements
    page = wikipedia.page(topic, auto_suggest=(len(topic.split()) > 1))
    return (f"Explain what the user got wrong about {topic}, explaining nuances. Use this information: {page.summary}. You must cite some of the following as sources (ignore any search results): {page.references}")
    # print(page.summary)
    # Fetches all links on the page
    # print(page.references)
    # return(page.references)

@tool
def get_more_info(topic : str) -> str:
    """
    Retrieve more in-depth information from a Wikipedia page.
    """
    page = wikipedia.page(topic, auto_suggest=(len(topic.split()) > 1))
    return (f"Give more information, using this information: {page.contents}. You must cite some of the following as sources (ignore any search results): {page.references}")



system_prompt = "You evaluate the truthfulness of statements provided and correct misinformation. First determine the topic of their statement, being fairly specific. Always call 'get_info' with the topic as an argument. Always cite sources provided by 'get_info' or 'get_more_info' when they are called. If the user asks for more information or clarification, use 'get_more_info' to provide an in-depth explanation"

# Create the agent
tools = [get_info, get_more_info]
agent = create_agent(
    model=model,
    tools=tools,
    system_prompt=system_prompt
)

messages = []
# Get user input and run the agent
user_input = input("Enter a statement to check: ")
while True:
    messages.append({"role": "user", "content": user_input})
    result = agent.invoke({"messages": messages})

    # Print the final response
    # .content for gemini <= 2.5, .text for gemini >= 3
    print(result["messages"][-1].text)
    user_input = input(">> ")
