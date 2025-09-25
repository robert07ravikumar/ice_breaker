import os
from dotenv import load_dotenv

load_dotenv()
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.tools import Tool
from langchain.agents import (create_react_agent, AgentExecutor)
from tools.tools import get_profile_url_tavily
from langchain import hub


def lookup(name: str) -> str:
    print("inside lookup method" + name)
    llm = ChatOpenAI(
        temperature=0,
        model_name="gpt-4o-mini",
        openai_api_key=os.environ["OPENAI_API_KEY"],
    )

    template = """
     given the full name {name_of_person} I want to find a link to their Twitter profile page, and extract from their usename.
     Your answer should contain only the person's username
    """

    prompt_template = PromptTemplate(
        template=template, input_variables=["name_of_person"]
    )

    tools_for_agent = [
     Tool(
      name="Crawl google 4 twitter profile page",
      func=get_profile_url_tavily,
      description="useful for when you need to get the twitter page url",
     )
    ]

    react_prompt = hub.pull("hwchase17/react")
    agent= create_react_agent(llm=llm, tools=tools_for_agent, prompt=react_prompt)
    agent_executor = AgentExecutor(agent=agent,tools=tools_for_agent,verbose=True)

    result = agent_executor.invoke(
     input={"input": prompt_template.format_prompt(name_of_person=name)}
    )

    linkedin_profile_url = result["output"]

    return linkedin_profile_url

if __name__ == "__main__":
    linkedin_profile_url = lookup("Elon Musk")
    print(linkedin_profile_url)