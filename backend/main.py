from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def index():
    return {"name":"Harshvardhan","age":24}

users = {
    1:{
        "name":"Harshvardhan",
        "age":24
    },
    2:{
        "name":"Pankaj",
        "age":22
    },
    3:{
        "name":"Vikrant",
        "age":23
    }
}
@app.get("/get-user-by-id/{user_id}")
def get_user_by_id(user_id:int):
    return users[user_id]