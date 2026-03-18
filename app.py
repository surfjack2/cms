
from fastapi import FastAPI
from database import Base, engine
from routers.auth_router import router as auth_router
from routers.entity_router import router as entity_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Certification Assessment CMS v9 Secure")

app.include_router(auth_router)
app.include_router(entity_router)

@app.get("/health")
def health():
    return {"status": "ok"}
