from google.adk.agents import LlmAgent
from google.adk.models import Gemini

from tools.knowledge_base import knowledge_base_search

agent = LlmAgent(
    model=Gemini(model="gemini-2.0-flash-exp"),
    name="triaging_agent",
    description="An Triaging agent that can understand and categorize support requests.",
    instruction="""Use the tools to triage support requests effectively.
    Identify the issue, gather necessary information, and provide relevant solutions or escalate as needed.
    And use the knowledge base tool to get relevant information from the knowledge base to help the user.
    Always ask clarifying questions if the user's request is ambiguous.
    """,
    tools=[knowledge_base_search.execute_search],
)
