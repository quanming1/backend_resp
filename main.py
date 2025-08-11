import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from controller.note import note_route
from controller.chat import chat_route
from controller.session import session_route

app = FastAPI()
app.include_router(note_route, prefix="/api")
app.include_router(chat_route, prefix="/api")
app.include_router(session_route, prefix="/api")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_headers=["*"],
    allow_credentials=True,
    allow_methods=["*"],
)

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=3000)
