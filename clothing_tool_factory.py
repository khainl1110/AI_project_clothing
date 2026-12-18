from agentscope.tool import ToolBase

from tools.clothing_tools import build_clothing_toolkit


async def clothing_tool_factory(
    user_id: str,
    agent_id: str,
    session_id: str,
) -> list[ToolBase]:
    """
    Provide clothing tools to AgentScope Studio.
    """

    return build_clothing_toolkit()