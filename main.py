import uvicorn
from fastapi import FastAPI
from controller.note import note_router

app = FastAPI()
app.include_router(note_router)

if __name__ == '__main__':
    uvicorn.run(app, host="127.0.0.1", port=3000)
