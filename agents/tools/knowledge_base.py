from __future__ import annotations

from typing import TYPE_CHECKING

from google.genai import types
from typing_extensions import override

from google.adk.utils.model_name_utils import is_gemini_1_model
from google.adk.utils.model_name_utils import is_gemini_model
from google.adk.tools.base_tool import BaseTool
from google.adk.tools.tool_context import ToolContext

if TYPE_CHECKING:
    from google.adk.models import LlmRequest


class KBSearch:
    def search(self, query: str) -> str:
        """
        Performs a dummy KB search.
        In a real scenario, this would search a knowledge base.
        """
        print(f"Searching KB for: {query}")
        if "password" in query.lower():
            return "KB Article: How to reset your password. Visit company.com/kb/123"
        else:
            return "No relevant KB article found."


class KnowledgeBaseTool(BaseTool):
    """A tool that is automatically invoked to search the internal knowledge base for relevant information.

    This tool integrates with a knowledge base system to retrieve relevant articles
    and information based on the user's query.
    """

    def __init__(self):
        super().__init__(
            name="knowledge_base_search",
            description="Search the internal knowledge base for relevant information",
        )
        self.kb_search = KBSearch()

    @override
    async def process_llm_request(
        self,
        *,
        tool_context: ToolContext,
        llm_request: LlmRequest,
    ) -> None:
        llm_request.config = llm_request.config or types.GenerateContentConfig()
        llm_request.config.tools = llm_request.config.tools or []

        if is_gemini_1_model(llm_request.model) or is_gemini_model(llm_request.model):
            kb_search_schema = {
                "name": "knowledge_base_search",
                "description": "Searches the internal knowledge base for information relevant to user queries",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "query": {
                            "type": "string",
                            "description": "The search query to find relevant information in the knowledge base",
                        }
                    },
                    "required": ["query"],
                },
            }
            llm_request.config.tools.append(
                types.Tool(function_declarations=[kb_search_schema])
            )
        else:
            raise ValueError(
                f"Knowledge base search tool is not supported for model {llm_request.model}"
            )

    async def execute_search(self, query: str) -> str:
        """Execute the knowledge base search using the KB search service.

        Args:
            query: The search query string

        Returns:
            The search results as a string
        """
        return self.kb_search.search(query)


knowledge_base_search = KnowledgeBaseTool()
