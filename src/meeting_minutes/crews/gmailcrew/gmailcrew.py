from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
from .tools.gmail_tool import GmailEmailDispatchTool
@CrewBase
class EmailDraftingCrew():
    """EmailDraftingCrew - Specialized crew for automated email composition and dispatch"""

    agents: List[BaseAgent]
    tasks: List[Task]

    @agent
    def automated_email_composition_specialist(self) -> Agent:
        return Agent(
            config=self.agents_config['automated_email_composition_specialist'],
            tools = [GmailEmailDispatchTool()], 
            verbose=True
        )

    @task
    def compose_and_dispatch_email_task(self) -> Task:
        return Task(
            config=self.tasks_config['compose_and_dispatch_email_task'],
        )

    @crew
    def crew(self) -> Crew:
        """Creates the EmailDraftingCrew for automated email composition and delivery"""
        
        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
        )
