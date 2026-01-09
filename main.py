from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from utils.db_connecton import engine, Base
from model import models  # ensure models are registered
from core.api.apis import router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Resume Parser")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # tighten in prod
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api/auth", tags=["Authentication"])

@app.get("/")
def root():
    return {"message": "Parser API is running"}



if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
