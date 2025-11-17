from logging import config
from typing import List

from crewai import Agent, Crew, Process, Task
from crewai.agents.agent_builder.base_agent import BaseAgent
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import FileWriterTool

meeting_summary_document_writer = FileWriterTool()
action_items_document_writer = FileWriterTool()
sentiment_analysis_document_writer = FileWriterTool()

@CrewBase
class MeetingDocumentationCrew():
    """MeetingDocumentationCrew - Specialized crew for comprehensive meeting analysis and documentation"""

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"


    @agent
    def transcript_analysis_and_summarization_specialist(self) -> Agent:
        return Agent(
            config=self.agents_config["transcript_analysis_and_summarization_specialist"],
            tools=[meeting_summary_document_writer, action_items_document_writer, sentiment_analysis_document_writer],
        )

    @agent
    def professional_documentation_composer(self) -> Agent:
        return Agent(
            config=self.agents_config["professional_documentation_composer"],
        )
    
    @task
    def extract_and_analyze_meeting_content_task(self) -> Task:
        return Task(
            config=self.tasks_config["extract_and_analyze_meeting_content_task"],
        )
    
    @task
    def compose_comprehensive_meeting_report_task(self) -> Task:
        return Task(
            config=self.tasks_config["compose_comprehensive_meeting_report_task"],
        )

    @crew
    def crew(self) -> Crew:
        """Creates the MeetingDocumentationCrew for comprehensive meeting analysis and report generation"""
        

        return Crew(
            agents=self.agents,  
            tasks=self.tasks,  
            process=Process.sequential,
            verbose=True,
        )
