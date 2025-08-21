from fastapi import FastAPI,HTTPException,status, Body
from services.dal import Dal
from pydantic import BaseModel
from models.soldier import Soldier
from typing import Any, Dict


app=FastAPI()
dal=Dal()

class SoldierIn(BaseModel):
    first_name: str
    last_name:  str
    phone_number: str
    rank: str




@app.get("/")
def home():
    return {"message": "hello"}


@app.get("/get_all")
def get_all():
    return dal.find_all()

@app.post("/soldiers", status_code=status.HTTP_201_CREATED)
def create_soldier(payload: SoldierIn):
    soldier = Soldier(
        first_name=payload.first_name,
        last_name=payload.last_name,
        phone_number=payload.phone_number,
        rank=payload.rank
    )
    inserted_id = dal.collection.insert_one(soldier.to_dict()).inserted_id
    return {"mongo_id": str(inserted_id)}

@app.delete("/soldiers/{id}")
def delete_soldier(id):
    deleted = dal.delete_data(id)
    if deleted == 0 :
        raise HTTPException(status_code=404, detail="Soldier not found")
    return deleted

@app.patch("/soldiers/{id}", response_model=Dict[str, int])
def update_soldier(id: int, update: Dict[str, Any] = Body(...)):
    modified = dal.update_data(id, update)
    if modified == 0:
        exists = dal.collection.find_one({"id": id})
        if not exists:
            raise HTTPException(status_code=404, detail="Soldier not found")
    return {"modified": modified}



