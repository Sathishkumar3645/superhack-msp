from a2a.server.apps import A2AStarletteApplication
from a2a.server.request_handlers import DefaultRequestHandler
from a2a.server.tasks import InMemoryTaskStore
from a2a.types import (
    AgentCapabilities,
    AgentCard,
    AgentSkill,
)
from core.orchestrator_exector import OrchestrationExecutor

orchestrator_skill = AgentSkill(
    id="orchestrator_agent",
    name="Orchestrator Agent",
    description="An orchestrator agent to get the right support from triaging agent to give knowledge base support and ticketing agent to create tickets. **Mainly used to orchestrate between multiple agents to provide end to end support.**",
    tags=["orchestrator", "triaging", "ticketing"],
    examples=[
        "orchestrate a support request",
        "handle this issue end to end",
        "manage my support needs",
    ],
)
orchestrator_agent_card = AgentCard(
    name="Orchestrator Agent",
    description="An agent that can orchestrate between multiple support agents to provide end to end support.",
    url="http://localhost:9999",
    version="1.0.0",
    default_input_modes=["text"],
    default_output_modes=["text"],
    capabilities=AgentCapabilities(streaming=True),
    skills=[orchestrator_skill],
    supports_authenticated_extended_card=True,
)


orchestrator_request_handler = DefaultRequestHandler(
    agent_executor=OrchestrationExecutor(),
    task_store=InMemoryTaskStore(),
)

orchestrator_server = A2AStarletteApplication(
    agent_card=orchestrator_agent_card,
    http_handler=orchestrator_request_handler,
)
