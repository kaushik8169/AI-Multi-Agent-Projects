crewai_trip_planner/main.py
# crewai_project.py
!pip install crewai openai
from crewai import Agent, Task, Crew
import os
api_key = os.getenv("OPENAI_API_KEY")


# ----------- AGENTS -----------

researcher = Agent(
    role="Destination Researcher",
    goal="Find best tourist places in Goa",
    backstory="Expert in travel research",
    verbose=True
)

budget_planner = Agent(
    role="Budget Planner",
    goal="Estimate trip cost for Goa",
    backstory="Finance expert for trips",
    verbose=True
)

itinerary_maker = Agent(
    role="Itinerary Generator",
    goal="Create a 3-day Goa itinerary",
    backstory="Professional travel planner",
    verbose=True
)

# ----------- TASKS -----------

task1 = Task(
    description="List top tourist places in Goa",
    agent=researcher,
    expected_output="List of places"
)

task2 = Task(
    description="Estimate budget for 3-day Goa trip in INR",
    agent=budget_planner,
    expected_output="Budget estimation"
)

task3 = Task(
    description="Create a detailed 3-day itinerary for Goa trip",
    agent=itinerary_maker,
    expected_output="Day-wise plan"
)

# ----------- CREW -----------

crew = Crew(
    agents=[researcher, budget_planner, itinerary_maker],
    tasks=[task1, task2, task3],
    verbose=True
)

# ----------- RUN -----------

if __name__ == "__main__":
    result = crew.kickoff()
    print("\nFINAL OUTPUT:\n")
    print(result)
