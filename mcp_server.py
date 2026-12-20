
import traceback
from typing import Any

from mcp.server import MCPServer

from services.clothing_service import get_clothes_tool
from services.build_clothing_set_service import find_clothing_set
from mcp.types import ToolAnnotations

mcp = MCPServer("ClothingAssistant")


@mcp.tool(annotations=ToolAnnotations(read_only_hint=True))
def search_clothes(
    brand: str = "",
    item_type: str = "",
    color: str = "",
    price_floor: float = 0,
    price_ceiling: float | None = None,
    sort_order: str | None = None,
    limit: int = 5,
) -> str:
    """
    Search clothing products by brand, type, color, and price.

    Args:
        brand: Brand to search for, such as Lacoste.
        item_type: Clothing type, such as polo or t-shirt.
        color: Desired color, such as red or navy.
        price_floor: Minimum price.
        price_ceiling: Maximum price.
        sort_order: 'cheapest' or 'expensive'.
        limit: Number of products to return, from 1 to 20.
    """
    try:
        return get_clothes_tool(
            brand=brand,
            item_type=item_type,
            color=color,
            price_floor=price_floor,
            price_ceiling=price_ceiling,
        sort_order=sort_order,
        limit=limit,
    )
    except Exception as e:
        print("SEARCH CLOTHES ERROR:", repr(e), flush=True)
        traceback.print_exc()
        raise


@mcp.tool(annotations=ToolAnnotations(read_only_hint=True))
def create_clothing_set(
    total_budget: float | None = None,
    shirt_allocation_percentage: float | None = None,
    outerwear_allocation_percentage: float | None = None,
    pant_allocation_percentage: float | None = None,
    threshold_percentage: float = 0.1,
    set_style: str = "default",
    brand: str | None = None,
) -> dict[str, Any]:
    """
    Find a clothing set containing a shirt, outerwear, and pants.

    Args:
        total_budget: Total budget for the clothing set.
        shirt_allocation_percentage: Budget fraction allocated to the shirt.
        outerwear_allocation_percentage: Budget fraction allocated to outerwear.
        pant_allocation_percentage: Budget fraction allocated to pants.
        threshold_percentage: Allowed price deviation from each category budget.
        set_style: Either 'default' or 'casual'.
        brand: Optional brand filter.
    """
    return find_clothing_set(
        total_budget=total_budget,
        shirt_allocation_percentage=shirt_allocation_percentage,
        outerwear_allocation_percentage=outerwear_allocation_percentage,
        pant_allocation_percentage=pant_allocation_percentage,
        threshold_percentage=threshold_percentage,
        set_style=set_style,
        brand=brand,
    )


if __name__ == "__main__":
    mcp.run(transport="stdio")
