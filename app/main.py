from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

users = []
next_id = 1

#  user input validation
class User(BaseModel):
    name: str
    email: str
    age: int

@app.get("/")
def home():
    return {"message": "FastAPI is running"}


# Create a new user
@app.post("/users", status_code=201)
def create_user(user: User):
    global next_id

    new_user = {
        "id": next_id,
        "name": user.name,
        "email": user.email,
        "age": user.age
    }

    users.append(new_user)
    next_id += 1

    return new_user


@app.get("/users")
def get_users():
    return users

# Get a user by ID
@app.get("/users/{user_id}")
def get_user(user_id: int):

    for user in users:
        if user["id"] == user_id:
            return user
#check if user exists, if not return 404
    raise HTTPException(status_code=404, detail="User not found")