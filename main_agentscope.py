import asyncio
from dotenv import load_dotenv

from agentscope.message import Msg
from agentscope.tool import Toolkit
from openai import APIStatusError
from agents.clothing_agent_agentscope import build_clothing_agent

from agents.clothing_agent_agentscope import (
    build_clothing_agent,
    build_mcp_client,
)

async def main():

    load_dotenv()

    mcp_client = build_mcp_client()
    
    await mcp_client.connect()
    print("Connected to Clothing MCP server.")

    toolkit = Toolkit(mcps=[mcp_client])
    agent = build_clothing_agent(toolkit=toolkit)

    while True:
        question = input("\nYou: ")

        if question.lower() in ["exit", "quit"]:
            break

        try:
            response = await agent.reply(
                Msg(
                name="user",
                role="user",
                content=[{"type": "text", "text": question}],
        )
            )
        except APIStatusError as e:
            print("Status:", e.status_code)
            print("Error body:", e.response.text)
            raise

        print("\nAgent:", response.get_text_content())


if __name__ == "__main__":
    asyncio.run(main())
    