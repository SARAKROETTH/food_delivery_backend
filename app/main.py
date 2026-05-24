from fastapi import FastAPI

from Database import Base, engine


app = FastAPI()

# For create all Table That was import above
Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return{
        "message": "Hello FastApi"
    }