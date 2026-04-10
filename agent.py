import os

from agent_framework import Agent
from agent_framework.openai import OpenAIChatClient
from dotenv import load_dotenv

from tools import get_masters_scores

load_dotenv()


DEFAULT_INSTRUCTIONS = "You are a friendly assistant. Keep your answers brief."


def get_agent(instructions: str = DEFAULT_INSTRUCTIONS) -> Agent:
    return Agent(
        client=OpenAIChatClient(
            azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
            model=os.getenv("AZURE_OPENAI_MODEL", "gpt-5.4-nano"),
            api_key=os.getenv("AZURE_OPENAI_API_KEY"),
        ),
        name="HelloAgent",
        instructions=instructions,
        tools=[get_masters_scores],
    )
