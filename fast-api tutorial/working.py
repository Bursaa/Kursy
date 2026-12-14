# Import necessary modules and classes from FastAPI, Pydantic, and typing
from fastapi import FastAPI, Path, Query
from typing import Optional
from pydantic import BaseModel

# Create a FastAPI app instance
app = FastAPI()

# Define a base route ("/") that returns a simple test response
@app.get("/")
def home():
    return {'Data': 'Testing data'}  # It always returns a JSON object

# Define another route ("/about") that returns information about the application
@app.get("/about")
def about():
    return {'Data': 'About'}

# Define a Pydantic model for the item with name, price, and optional brand
class Item(BaseModel):
    name: str
    price: float
    brand: Optional[str] = None

# Define a Pydantic model for updating an item with optional name, price, and brand
class UpdateItem(BaseModel):
    name: Optional[str] = None
    price: Optional[float] = None
    brand: Optional[str] = None

# Create an empty inventory dictionary to store items
inventory = {}

# Define a route ("/getitem/{item_id}") to get an item by its ID
@app.get("/getitem/{item_id}")
def get_item(item_id: int = Path(description="The ID of the item to retrieve")):
    return inventory[item_id]

# Define a route ("/get-by-name") to get an item by its name or test parameter
@app.get("/get-by-name")
def get_item_by_name(*, name: Optional[str] = None, test: int):
    for item_id in inventory:
        if inventory[item_id].name == name:
            return inventory[item_id]
    return {"Data": 'Not found'}

# Define a route ("/create-item/{item_id}") to create a new item with a given ID
@app.post("/create-item/{item_id}")
def create_item(item_id: int, item: Item):
    if item_id in inventory:
        return {'Error': 'Item already exists'}
    
    inventory[item_id] = item
    return inventory[item_id]

# Define a route ("/update-item/{item_id}") to update an item by its ID
@app.put("/update-item/{item_id}")
def update_item(item_id: int, item: UpdateItem):
    if item_id not in inventory:
        return {'error': 'Item not found'}
    
    if item.name is not None:
        inventory[item_id].name = item.name 
    
    if item.price is not None:
        inventory[item_id].price = item.price 

    if item.brand is not None:
        inventory[item_id].brand = item.brand 
    
    return inventory[item_id]

# Define a route ("/delete-item") to delete an item by its ID
@app.delete("/delete-item")
def delete_item(item_id: int = Query(..., description="The ID of the item to delete")):
    if item_id not in inventory:
        return {'Error': 'ID does not exist'}
    del inventory[item_id]
    return {'Success': "Item deleted successfully"}