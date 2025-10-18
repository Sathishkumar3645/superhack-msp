from starlette.applications import Starlette
import uvicorn
from orchestrator_agent import orchestrator_server

from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file


def __main__():
    app = Starlette()

    app.mount("/", orchestrator_server.build())

    uvicorn.run(app, host="0.0.0.0", port=9999)


if __name__ == "__main__":
    __main__()
