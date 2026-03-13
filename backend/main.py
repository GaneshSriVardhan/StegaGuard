from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes import users,friends,notifications,encode_router, messages_router, decode_router

app=FastAPI()

app.add_middleware(
CORSMiddleware,
allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
allow_methods=["*"],
allow_headers=["*"]
)

@app.get("/")
def home():
    return {"message": "StegaGuard Backend Running"}

app.include_router(users.router,prefix="/api")
app.include_router(friends.router,prefix="/api")
app.include_router(notifications.router,prefix="/api")
app.include_router(encode_router.router,prefix="/api")
app.include_router(messages_router.router,prefix="/api")
app.include_router(decode_router.router,prefix="/api")