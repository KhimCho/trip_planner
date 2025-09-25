from crewai import Crew

from .agents import CustomTripAgents
from .tasks import CustomTripTasks


class CustomTripCrew:
    def __init__(self, origin, destination, interests, trip_range):
        self.origin = origin
        self.destination = destination
        self.interests = interests
        self.trip_range = trip_range

    def run(self):
        # Define your custom agents and tasks in agents.py and tasks.py
        agents = CustomTripAgents()
        tasks = CustomTripTasks()

        # Define your custom agents and tasks here
        city_selection_agent_1 = agents.city_selection_agent()
        local_expert_agent_2 = agents.local_expert_agent()
        travel_concierge_agent_3 = agents.travel_concierge_agent()

        # Custom tasks include agent name and variables as input
        identify_task_1 = tasks.identify_task(
            city_selection_agent_1,
            self.origin,
            self.destination,
            self.interests,
            self.trip_range,
        )

        gather_task_2 = tasks.gather_task(
            local_expert_agent_2,
            self.origin,
            self.interests,
            self.trip_range,
        )

        plan_task_3 = tasks.plan_task(
            travel_concierge_agent_3,
            self.origin,
            self.interests,
            self.trip_range,
        )

        # Define your custom crew here
        crew = Crew(
            agents=[
                city_selection_agent_1,
                local_expert_agent_2,
                travel_concierge_agent_3,
            ],
            tasks=[identify_task_1, gather_task_2, plan_task_3],
            verbose=True,
        )

        result = crew.kickoff()
        return result