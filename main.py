from fastapi import FastAPI, Form
from pydantic import BaseModel, Field, HttpUrl
from typing import List, Set, Optional
from uuid import UUID
from datetime import date, datetime, time, timedelta

class Event(BaseModel):
    event_id: UUID
    start_date: date
    start_time: datetime
    end_time: datetime
    repeate_time: time
    execution_after: timedelta

class Profile(BaseModel):
    name: str = Field(example="Please enter the user name")
    email: str = Field(description= "User personal email")
    age: int

class Image(BaseModel):
    url: HttpUrl
    name: str



class Product(BaseModel):
    name: str
    price: int = Field(gt=0, description="Item price must be greater than zero")
    discount: int = Field(ge=0, le=100, description="Discount percentage")
    discounted_price: Optional[float] = None
    tags: Set[str] = Field(default_factory=set, example="[electronics, phone]")
    images: List[Image]

    class Config:
        schema_extra = {
            "example": {
                "name": "Phone",
                "price": 100,
                "discount": 10,
                "tags": ["electronic", "computer"],
                "images": [
                    {
                        "url": "http://www.google.com/image",
                        "name": "phone image"
                    },
                    {
                        "url": "http://www.google.com/image",
                        "name": "computer image"
                    }
                ]
            }
        }
 
class Offer(BaseModel):
    name: str
    description: str
    price: float
    products: List[Product]

app = FastAPI()

@app.get('/')
def get_app():
    return "Hello asspp"

@app.post("/login")
def login(username: str = Form(...), password: str = Form(...)):
    return {"username": username}

@app.post("/event")
def addEvent(event: Event):
    return event
@app.post('addOffer')
def addOffer(offer: Offer):
    return offer
@app.post('/addproduct/{product_id}')
def addproduct(product: Product, product_id: int, category: str):
    product.discounted_price = product.price - (product.price * product.discount) /100
    return {"product_id": product_id, "product": product, "category": category}
@app.post('/profile')
def app_user(profile:Profile):
    return f'user data: {profile}'
