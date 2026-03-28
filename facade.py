
from factory import AgentFactory

from crewai import Task, Crew, Process


class CrewFacade:
    def __init__(self):
        self.researcher = AgentFactory.create_agent("researcher")
        self.writer = AgentFactory.create_agent("writer")

    def run(self, topic):
        research_task = Task(
            description=f"Find clear and relevant information about {topic}",
            agent=self.researcher,
            expected_output=f"A short research summary about {topic}"
        )

        writing_task = Task(
            description=f"Using the research collected about {topic}, write a simple, clear and beginner-friendly explanation.",
            agent=self.writer,
            expected_output=f"A clean explanation about {topic}"
        )

        crew = Crew(
            agents=[self.researcher, self.writer],
            tasks=[research_task, writing_task],
            process=Process.sequential,
            verbose=True
        )

        return crew.kickoff()