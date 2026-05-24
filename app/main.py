from fastapi import FastAPI

from Database import Base, engine

# Import Models
from models.user import User
from models.user_role import UserRole
from models.role import Roles
from models.code_otp import CodeOtp
from models.user_loaction import UserLocation

#Import Router
from routes.AuthRoute import router as UserRoutes

app = FastAPI()

# For create all Table That was import above
Base.metadata.create_all(bind=engine)

#Add Router 
app.include_router(UserRoutes)

@app.get("/")
def root():
    return{
        "message": "Hello FastApi"
    }