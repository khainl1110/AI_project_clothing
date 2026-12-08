from databases import client

collection = client["web_scrap"]["clothes"]

def find_clothing_set(
    total_budget=None,
    shirt_allocation_percentage=None,
    outerwear_allocation_percentage=None,
    pant_allocation_percentage=None,
    threshold_percentage=0.1,
    set_style="default",
    brand=None,
):
    """
    Find a clothing set containing:
      - shirt
      - outerwear
      - pant

    Searches MongoDB directly and selects the cheapest item
    within each category's allocated budget range.
    """

    # Validate inputs
    if total_budget is None:
        raise ValueError("total_budget is required.")

    allocations = [
        shirt_allocation_percentage,
        outerwear_allocation_percentage,
        pant_allocation_percentage,
    ]

    if any(value is None for value in allocations):
        raise ValueError(
            "All three allocation percentages are required."
        )

    if any(not 0 <= value <= 1 for value in allocations):
        raise ValueError("Allocation percentages must be between 0 and 1.")

    if abs(sum(allocations) - 1.0) > 1e-6:
        raise ValueError("Allocation percentages must add up to 1.")

    if not 0 <= threshold_percentage < 1:
        raise ValueError("threshold_percentage must be between 0 and 1.")

    if set_style not in ("default", "casual"):
        raise ValueError("set_style must be 'default' or 'casual'.")

    # Find the cheapest matching item within a budget range
    def find_item(category_query, target_budget):
        min_price = target_budget * (1 - threshold_percentage)
        max_price = target_budget * (1 + threshold_percentage)

        query = {
            "$and": [
                category_query,
                {
                    "price": {
                        "$gte": min_price,
                        "$lte": max_price,
                    }
                },
            ]
        }

        if brand:
            query["$and"].append({"brand": brand})

        return collection.find_one(
            query,
            {"_id": 0},
            sort=[("price", 1)],
        )

    # Calculate category budgets
    shirt_budget = total_budget * shirt_allocation_percentage
    outerwear_budget = total_budget * outerwear_allocation_percentage
    pant_budget = total_budget * pant_allocation_percentage

    # Shirt category
    exclude_undershirt = {
        "name": {"$not": {"$regex": "undershirt", "$options": "i"}}
    }

    if set_style == "casual":
        shirt_query = {
            "$and": [
                {"type": {"$regex": "shirt", "$options": "i"}},
                {"type": {"$not": {"$regex": "polo", "$options": "i"}}},
                exclude_undershirt,
            ]
        }

        shirt = find_item(shirt_query, shirt_budget)

        # Fall back to polo if no casual shirt is found
        if shirt is None:
            polo_query = {
                "$and": [
                    {"type": {"$regex": "polo", "$options": "i"}},
                    exclude_undershirt,
                ]
            }
            shirt = find_item(polo_query, shirt_budget)

    else:
        polo_query = {
            "$and": [
                {"type": {"$regex": "polo", "$options": "i"}},
                exclude_undershirt,
            ]
        }
        shirt = find_item(polo_query, shirt_budget)

    # Outerwear category: jacket or coat
    outerwear_query = {
        "$or": [
            {"type": {"$regex": "jacket", "$options": "i"}},
            {"type": {"$regex": "coat", "$options": "i"}},
        ]
    }

    outerwear = find_item(outerwear_query, outerwear_budget)

    # Pants category
    pant_query = {
        "type": {"$regex": "pant", "$options": "i"}
    }

    pant = find_item(pant_query, pant_budget)

    return {
        "shirt": shirt,
        "outerwear": outerwear,
        "pant": pant,
    }
