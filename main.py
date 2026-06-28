from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="Basic FastAPI CI/CD App",
    description="A simple FastAPI app with GitHub Actions workflow",
    version="1.0.0"
)


class Item(BaseModel):
    name: str
    description: str = None
    price: float


@app.get("/")
def read_root():
    """Root endpoint"""
    return {"message": "Welcome to FastAPI CI/CD App!", "status": "healthy"}


@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "ok", "service": "fastapi-app"}


@app.post("/items")
def create_item(item: Item):
    """Create a new item"""
    return {
        "id": 1,
        "name": item.name,
        "description": item.description,
        "price": item.price
    }


@app.get("/items/{item_id}")
def get_item(item_id: int):
    """Get item by ID"""
    return {
        "id": item_id,
        "name": "Sample Item",
        "price": 99.99
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)