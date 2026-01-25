from fastapi import FastAPI
from auth import router as auth_router

app = FastAPI(title="XOSOP Backend")

app.include_router(auth_router)

@app.get("/")
def root():
    return {"message": "XOSOP backend running"}

@app.get("/health")
def health():
    return {"status": "ok"}
