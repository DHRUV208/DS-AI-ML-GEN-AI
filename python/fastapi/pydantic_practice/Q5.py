# Q5. Product Model, Lax Coercion, & Multi-Error Inspection (Easy — 8 Points — Step 1)
# Create a Pydantic BaseModel named Product with fields:

# product_id: int
# name: str
# price: float
# in_stock: bool
# Tasks:
from pydantic import BaseModel, ValidationError, Field
from typing import Annotated

class Product(BaseModel):
    product_id:int
    name: str
    price: float
    in_stock: bool

model_validate = {
    "product_id": "50",
    "name": "Mechanical Keyboard",
    "price": "199.99",
    "in_stock": "yes"
}

model_invalid = {
    "product_id":12.7,
     "name":101
      
}
try:
    p1 = Product(**model_validate)
    p2 = Product(**model_invalid)
    print(p1)
    print(p2)
    print(type(p1.product_id))
    print(type(p1.name))
    print(type(p1.price))
    print(p1.in_stock)
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(f"loc -> {err['loc']}, type -> {err['type']}, message -> {err['msg']} ")
    
# Valid Coerced Path: Validate {"product_id": "50", "name": "Mechanical Keyboard", "price": "199.99", "in_stock": "yes"}, print the model, and print type(...) for all 4 attributes to prove coercion happened.
# Broken Input Path (All-at-Once Errors): Inside try / except ValidationError as e:, test an invalid payload with at least 3 simultaneous errors (for example: product_id=12.7 [lossy float], name=101 [int passed to str in v2], and missing price). Print e.error_count() and loop over e.errors() printing err["loc"], err["type"], and err["msg"].

