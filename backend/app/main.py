from fastapi import FastAPI
from app.database import Base, engine
from app.models.user import User
from app.routes.auth import router as auth_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="HostelFix API")

# force-include auth router
app.include_router(auth_router)

@app.get("/")
def root():
    return {"message": "HostelFix backend running"}
