from agentscope.tool import FunctionTool, Toolkit
from services.build_clothing_set_service import find_clothing_set
from services.clothing_service import get_clothes_tool

def build_clothing_toolkit():
    return Toolkit(
        tools=[
            FunctionTool(
                get_clothes_tool,
                is_read_only=True,
            ),
            FunctionTool(
                find_clothing_set,
                is_read_only=True,
            )
        ]
    )