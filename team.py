from agno.agent import Agent
from agno.models.openai import OpenAIResponses
from agno.models.groq import Groq
from dotenv import load_dotenv
from agno.team import Team


load_dotenv()

eng_agent=Agent(name="english agent",role="answer questions in english")
french_agent=Agent(name="french agent",role="answer questions in french")
hindi_agent=Agent(name="hindi agent",role="answer questions in hindi")


team=Team(
    name="translation team",
    members=[eng_agent,french_agent,hindi_agent],
    model=Groq(id="qwen/qwen3-32b"),
    markdown=True,
    show_members_responses=True,
    instructions=["all members must answer the question . answer should be short and precise. answer should be in the language of the agent."],
)


team.print_response("what is the capital of france?")