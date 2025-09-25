import os
from textwrap import dedent

from crewai import LLM, Agent
from dotenv import load_dotenv

# from langchain.llms import OpenAI, Ollama
from langchain_openai import ChatOpenAI
from pydantic import SecretStr

from .tools.calculator import Calculator
from .tools.search import SearchTools

load_dotenv()
# This is an example of how to define custom agents.
# You can define as many agents as you want.
# You can also define custom tasks in tasks.py

API_KEY = os.getenv("API_KEY", "dummy")
BASE_URL = os.getenv("BASE_URL", "none")
_api_key = SecretStr(API_KEY)
MODEL = os.getenv("MODEL", "Qwen3-30B-A3B-Instruct-2507")

class CustomTripAgents():
    def __init__(self):
        # self.OpenAIGPT35 = ChatOpenAI(model_name="gpt-3.5-turbo", temperature=0.7)
        # self.OpenAIGPT4 = ChatOpenAI(model_name="gpt-4", temperature=0.7)
        # self.Ollama = Ollama(model="openhermes")
        print(API_KEY)
        print(BASE_URL)
        print(MODEL)
        self.llm = ChatOpenAI(
            model=MODEL,
            temperature=0.7,
            api_key=_api_key,
            base_url=BASE_URL,
        )
        print("done init")

    def city_selection_agent(self):
        return Agent(
            role="City Selection Expert",
            backstory=dedent(
                """
                An expert in fast analyzing travel data to pick ideal destinations
                """
            ),
            goal=dedent(
                """
                Select quickly the best city based on weather, season, and prices.
                """
            ),
            tools=[SearchTools()],
            llm=self.llm,
            # allow_delegation=False,
            verbose=True,
            # llm=self.OpenAIGPT35,
        )

    def local_expert_agent(self):
        return Agent(
            role="Local Expert",
            backstory=dedent(
                """
                An expert in fast providing local insights and recommendations
                """
            ),
            goal=dedent(
                """
                Offer quickly personalized suggestions based on
                user preferences and location
                """
            ),
            tools=[SearchTools()],
            # allow_delegation=False,
            verbose=True,
            # llm=self.OpenAIGPT35,
            llm=self.llm,
        )

    def travel_concierge_agent(self):
        return Agent(
            role="Travel Concierge",
            backstory=dedent(
                """
                A specialist in travel planning and logistics with decades of experience
                """
            ),
            goal=dedent(
                """
                Create quickly the most amazing travel itineraries 
                with budget and packing suggestions for the city
                """
            ),
            # tools=[tool_1, tool_2],
            tools=[SearchTools(), Calculator()],
            # allow_delegation=False,
            verbose=True,
            # llm=self.OpenAIGPT4,
            llm=self.llm,
        )
