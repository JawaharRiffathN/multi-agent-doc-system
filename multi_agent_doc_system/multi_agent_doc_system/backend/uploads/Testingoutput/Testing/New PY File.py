from fastapi import FastAPI

app = FastAPI()

@app.get("/users")
def get_users():
    return {"msg": "hello"}

@app.post("/login")
def login():
    return {"status": "ok"}
