
from pathlib import Path

import uvicorn

from agentscope.app import create_app
from agentscope.app.message_bus import InMemoryMessageBus
from agentscope.app.storage import RedisStorage
from agentscope.app.workspace_manager import LocalWorkspaceManager

from clothing_tool_factory import clothing_tool_factory


# Project directories
BASE_DIR = Path(__file__).resolve().parent
WORKSPACE_DIR = BASE_DIR / "workspaces"

WORKSPACE_DIR.mkdir(parents=True, exist_ok=True)


# 1. Storage: persist agents and sessions in Redis
storage = RedisStorage(
    host="localhost",
    port=6379,
)


# 2. Message bus: in-memory event communication
message_bus = InMemoryMessageBus()


# 3. Workspace manager: local agent workspaces
workspace_manager = LocalWorkspaceManager(
    basedir=str(WORKSPACE_DIR),
)


# Create AgentScope application
app = create_app(
    storage=storage,
    message_bus=message_bus,
    workspace_manager=workspace_manager,
    extra_agent_tools=clothing_tool_factory,
    title="Clothing AI Assistant",
)


if __name__ == "__main__":
    uvicorn.run(
        app,
        host="127.0.0.1",
        port=8000,
    )
