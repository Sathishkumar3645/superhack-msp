from google.adk.agents import LlmAgent
from google.adk.models import Gemini

agent = LlmAgent(
    model=Gemini(model="gemini-2.0-flash-exp"),
    name="ticketing_agent",
    description="A Ticketing agent that can create support tickets based on user issues.",
    instruction="""Use the tools to create support tickets effectively.
    Gather necessary information from the user about their issue.
    Create a ticket with all relevant details.

    Always confirm the ticket creation with the user.
    Ask clarifying questions if the user's request is ambiguous.

    Create tickets in the following format:
    - Issue Title
    - Description
    - Priority Level
    - Contact Information

    And use the attached tools to create the ticket in the system.
    """,
    tools=[],
)
