
from fastapi import FastAPI
from app.routers import auth, users, ai

app = FastAPI(title="MentisFlow Pro Backend")

app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(users.router, prefix="/users", tags=["Users"])
app.include_router(ai.router, prefix="/ai", tags=["AI"])

@app.get("/")
def root():
    return {"message": "MentisFlow Pro running"}
