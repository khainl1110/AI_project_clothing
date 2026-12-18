import logging
from contextlib import asynccontextmanager

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from openai import APIStatusError
from agentscope.message import Msg

from agents.clothing_agent_agentscope import build_clothing_agent

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    load_dotenv()

    logger.info("Initializing Clothing Assistant...")
    app.state.agent = build_clothing_agent()

    yield

    logger.info("Shutting down Clothing Assistant...")


app = FastAPI(
    title="AI Clothing Assistant",
    version="1.0.0",
    lifespan=lifespan,
)


class ChatRequest(BaseModel):
    message: str


@app.get("/health")
async def health():
    return {"status": "healthy"}


@app.post("/chat")
async def chat(request: ChatRequest):

    try:
        response = await app.state.agent.reply(
            Msg(
                name="user",
                role="user",
                content=[
                    {
                        "type": "text",
                        "text": request.message,
                    }
                ],
            )
        )

        return {
            "response": response.get_text_content()
        }

    except APIStatusError as e:
        logger.exception("Mistral API request failed")

        raise HTTPException(
            status_code=502,
            detail="The language model provider returned an error.",
        )

    except Exception:
        logger.exception("Unexpected error during agent execution")

        raise HTTPException(
            status_code=500,
            detail="An unexpected error occurred.",
        )
