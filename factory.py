from crewai import Agent
from crewai_tools import SerperDevTool



class AgentFactory:
    @staticmethod
    def create_agent(agent_type: str) -> Agent:
        if agent_type == "researcher":
            return Agent(
                role="Researcher",
                goal="Find clear and relevant information",
                backstory="You are very good at finding reliable information and summarizing key ideas.",
                verbose=True,
                tools= [SerperDevTool()],
            )

        elif agent_type == "writer":
            return Agent(
                role="Writer",
                goal="Write clear and simple explanations",
                backstory="You are very good at explaining things clearly and simply.",
                verbose=True
            )

        else:
            raise ValueError("Unknown agent type")
