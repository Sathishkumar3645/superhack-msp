import logging

from typing import Any
from uuid import uuid4

import httpx

from a2a.client import A2ACardResolver, A2AClient
from a2a.types import (
    AgentCard,
    MessageSendParams,
    SendMessageRequest,
    SendStreamingMessageRequest,
)
from a2a.utils.constants import AGENT_CARD_WELL_KNOWN_PATH

from fastapi import FastAPI, APIRouter

app = FastAPI()
router = APIRouter()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

uuid_for_session = "4b51d90e-900b-4843-9a88-119521f1dcbb"


@router.post("/send_message")
async def send_message(query: str) -> Any:
    timeout = httpx.Timeout(180.0)
    async with httpx.AsyncClient(timeout=timeout) as httpx_client:
        base_url = "http://localhost:9999"

        resolver = A2ACardResolver(
            httpx_client=httpx_client,
            base_url=base_url,
            agent_card_path=AGENT_CARD_WELL_KNOWN_PATH,
        )
        final_agent_card_to_use: AgentCard | None = None
        __public_card = await resolver.get_agent_card()

        final_agent_card_to_use = __public_card
        client = A2AClient(
            httpx_client=httpx_client, agent_card=final_agent_card_to_use
        )
        logger.info("A2AClient initialized.")

        send_message_payload: dict[str, Any] = {
            "message": {
                "role": "user",
                "parts": [{"kind": "text", "text": query}],
                "messageId": uuid_for_session,
            },
        }
        request = SendMessageRequest(
            id=str(uuid_for_session), params=MessageSendParams(**send_message_payload)
        )

        response = await client.send_message(request)
        print(response.model_dump(mode="json", exclude_none=True))

        streaming_request = SendStreamingMessageRequest(
            id=str(uuid_for_session), params=MessageSendParams(**send_message_payload)
        )

        stream_response = client.send_message_streaming(streaming_request)

        all_chunks = []
        async for chunk in stream_response:
            chunk_data = chunk.model_dump(mode="json", exclude_none=True)
            all_chunks.append(chunk_data)

        return {"response": all_chunks}


app.include_router(router)

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
