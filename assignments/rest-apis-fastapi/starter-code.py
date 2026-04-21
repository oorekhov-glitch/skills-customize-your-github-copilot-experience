"""
FastAPI Starter Code
Build your REST API using this template
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

# Initialize FastAPI app
app = FastAPI(title="Item API")

# Define Pydantic models for request/response validation
class Item(BaseModel):
    """Item model for request/response"""
    id: Optional[int] = None
    name: str
    description: Optional[str] = None
    price: float


# In-memory storage (replace with database in production)
items_db: List[Item] = []


# TODO: Implement your endpoints below

# Example GET endpoint (replace with your implementation)
@app.get("/items", response_model=List[Item])
async def get_items(skip: int = 0, limit: int = 10):
    """
    Get a list of items with optional filtering
    
    Query Parameters:
    - skip: Number of items to skip (default: 0)
    - limit: Maximum number of items to return (default: 10)
    """
    return items_db[skip : skip + limit]


# Example POST endpoint (replace with your implementation)
@app.post("/items", response_model=Item)
async def create_item(item: Item):
    """
    Create a new item
    
    Request Body:
    - name (required): Name of the item
    - description (optional): Item description
    - price (required): Price of the item
    """
    if item.id is None:
        item.id = len(items_db) + 1
    
    items_db.append(item)
    return item


# TODO: Add more endpoints here:
# - GET /items/{item_id} - Get a specific item
# - PUT /items/{item_id} - Update an item
# - DELETE /items/{item_id} - Delete an item


if __name__ == "__main__":
    import uvicorn
    
    # Run the FastAPI app locally
    # Install uvicorn: pip install uvicorn
    # Run with: python starter-code.py
    uvicorn.run(app, host="0.0.0.0", port=8000)
