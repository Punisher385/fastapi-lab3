from fastapi import APIRouter, HTTPException
from app.schemas.user import UserCreate, UserUpdate, User
from app.database.fake_db import users_db

router = APIRouter(prefix="/users", tags=["Users"])

user_id_counter = 1


@router.get("/")
def get_users():
    return list(users_db.values())


@router.get("/{user_id}")
def get_user(user_id: int):
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    return users_db[user_id]


@router.post("/")
def create_user(user: UserCreate):
    global user_id_counter
    new_user = user.dict()
    new_user["id"] = user_id_counter
    users_db[user_id_counter] = new_user
    user_id_counter += 1
    return new_user


@router.put("/{user_id}")
def update_user(user_id: int, user: UserUpdate):
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")

    stored_user = users_db[user_id]
    update_data = user.dict(exclude_unset=True)
    stored_user.update(update_data)

    return stored_user


@router.delete("/{user_id}")
def delete_user(user_id: int):
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")

    del users_db[user_id]
    return {"message": "User deleted"}