from databases import client 

def get_clothes_tool(
    brand: str = "",
    item_type: str = "",
    color: str = "",
    price_floor: float = 0,
    price_ceiling: float = None,
    sort_order: str = None,
    limit: int = 5,
) -> str:
    """Search clothing products by brand, type, and color.

    Args:
            brand: Brand to search for, such as Lacoste.
            item_type: Clothing type, such as polo or t-shirt.
            color: Desired color, such as red or navy.
            price_floor: Minimum price.
            price_ceiling: Maximum price.
            sort_order: 'cheapest' or 'expensive'.
            limit: The number of products to return.
    """

    if not 1 <= limit <= 20:
        return "Limit must be between 1 and 20."

    products = get_clothes(
        brand=brand or None,
        item_type=item_type or None,
        color=color or None,
        price_floor=price_floor or None,
        price_ceiling=price_ceiling or None,
        sort_order=sort_order or None,
        limit=limit,
    )

    return str(products)

def get_clothes(limit=None, sort_order=None, item_type=None, color=None, brand=None, price_ceiling=None, price_floor=None):
  """
  Retrieves clothing items specifically from the 'lacoste' collection.

  Args:
    limit: Optional integer, the number of clothes to retrieve
    sort_order: Optional string, 'cheapest' or 'expensive' to sort by price.
    item_type: Optional string or list of strings, 'polo', 'shirt', 'jacket', 'trouser', 'sneaker', 'backpack', 'belt', or 'shoe' to filter by item type(s).
    color: Optional string or list of strings, to filter items by color (e.g., 'dark', 'beige', or ['red', 'blue']).
    brand: Optional string, to filter items by brand (e.g., 'Lacoste', 'Ralph Lauren').

  Returns:
    A list of dictionaries, where each dictionary represents a clothing item.
  """
  # Using the database name specified by the user
  lacoste_db = client['web_scrap']
  collection = lacoste_db['clothes']


  query = {}
  price_query = {}
  if brand is not None:
    query['brand'] = brand
  if item_type is not None:
    if isinstance(item_type, str):
        item_type = [item_type]
    query["type"] = {"$in": item_type}
  if color is not None:
    # Convert single string to list
    if isinstance(color, str):
        color = [color]
    color_conditions = [
        {"colors": {"$regex": c, "$options": "i"}}
        for c in color # Filter out None values
    ]
    query["$or"] = color_conditions
  if price_ceiling is not None:
    price_query['$lt'] = price_ceiling
  if price_floor is not None:
    price_query['$gt'] = price_floor

  if price_query:
    query['price'] = price_query

  print("Input parameters:")
  print({
      "brand": brand,
      "item_type": item_type,
      "color": color,
      "price_floor": price_floor,
      "price_ceiling": price_ceiling,
      "sort_order": sort_order,
      "limit": limit,
  })
  print("MongoDB query", query)
  retrieved_data = collection.find(query, {'_id': 0})
  if limit is not None:
    retrieved_data = retrieved_data.limit(limit)

  if sort_order is not None:
    if sort_order == 'expensive':
        retrieved_data = retrieved_data.sort("price", -1)
    elif sort_order == 'cheapest':
        retrieved_data = retrieved_data.sort("price", 1)
  data_list = list(retrieved_data)  # consume cursor ONCE
  return (data_list)

