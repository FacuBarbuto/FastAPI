from typing import Union
from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()
class item(BaseModel):
    name: str
    price: float
    is_offer: Union[float, None] = None
@app.get("/")
def read_root():
    return {"Hello": "World"}
@app.get("/hola")
def hola_mundo():
    return {"Hola": "Mundo"}
@app.get("/items/{item_id}")
def read_item(item_id: int, q: Union[str, None] = None):
    return {"item_id": item_id, "q": q}
@app.get("/calculadora")
def calculadora(n1: float,n3:float):
    return{"suma": n1+n3}
@app.put("/items/{item_id}")
def update_item(item_id: int, item: item):
    return {"item_name": item.name, "item_id": item_id, "item_price": item.price, "item_offer": item.is_offer}