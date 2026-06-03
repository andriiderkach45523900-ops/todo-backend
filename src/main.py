from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from tasks.router import router as tasks_router

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(tasks_router)


@app.get("/")
def read_root():
    return {"message": "Hello, world!"}
