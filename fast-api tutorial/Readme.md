# FastAPI Inventory Management API

This is a simple FastAPI project that demonstrates basic inventory management functionalities, including creating, updating, retrieving, and deleting items.

## Prerequisites

- Python 3.7 or higher
- [FastAPI](https://fastapi.tiangolo.com/)
- [Uvicorn](https://www.uvicorn.org/)
- [Pydantic](https://pydantic-docs.helpmanual.io/)

## Getting Started

From this directory, install the pinned dependencies in a virtual environment:
```bash
pip install -r requirements.txt
```

Run the FastAPI application:
```bash
uvicorn working:app --reload
```

The API is available at http://127.0.0.1:8000. Inventory is stored in
memory and is lost when the server restarts.

## API endpoints

- **GET /:** Home endpoint returning a simple test response.
- **GET /about:** Endpoint providing information about the application.
- **GET /getitem/{item_id}:** Retrieve an item by its ID.
- **GET /get-by-name:** Retrieve an item by its name or test parameter.
- **POST /create-item/{item_id}:** Create a new item with a given ID.
- **PUT /update-item/{item_id}:** Update an item by its ID.
- **DELETE /delete-item:** Delete an item by its ID.

## Models

- **Item:** Pydantic model representing an item with name, price, and optional brand.
- **UpdateItem:** Pydantic model for updating an item with optional name, price, and brand.

## Documentation

FastAPI automatically generates API documentation. Visit [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) to explore and interact with the API using Swagger UI.
