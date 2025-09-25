# import os
# from crewai import Agent, Task, Crew, Process
# from langchain_openai import ChatOpenAI
# from decouple import config
# from crewai import Crew
from dotenv import load_dotenv
from fastapi import FastAPI

from api.v1.routers import trip_planning

# from textwrap import dedent
# from .utils.agents import CustomTripAgents
# from .utils.tasks import CustomTripTasks

load_dotenv()
# Load environment variables from .env file

# os.environ["OPENAI_API_KEY"] = config("OPENAI_API_KEY")
# os.environ["OPENAI_ORGANIZATION"] = config("OPENAI_ORGANIZATION_ID")

# This is the main class that you will use to define your custom crew.
# You can define as many agents and tasks as you want in agents.py and tasks.py

app = FastAPI()

@app.get("/health")
def read_root():
    return {"ok": True}


app.include_router(router=trip_planning.router)




# This is the main function that you will use to run your custom crew.
# if __name__ == "__main__":
    # print("## Welcome to Trip planner Crew")
    # print("-------------------------------")
    # origin = input(dedent("""Enter your origin: """))
    # destination = input(dedent("""Enter your destination: """))
    # interests = input(dedent("""Enter your interests (comma-separated): """))
    # trip_range = input(dedent("""Enter your trip date range: """))

    # custom_crew = CustomTripCrew(origin, destination, interests, trip_range)
    # result = custom_crew.run()
    # print("\n\n########################")
    # print("## Here is you custom crew run result:")
    # print("########################\n")
    # print(result)
