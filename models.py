from pydantic import BaseModel

class ProductResponse(BaseModel):
    id: int
    title: str
    year: int
    genre: str
    rating: float
    director: str
    duration_min: int

    class Config:
        from_attributes=True