from fastapi import FastAPI

app = FastAPI(title="XOSOP Backend")

@app.get("/")
def root():
    return {"message": "XOSOP backend running"}

@app.get("/health")
def health():
    return {"status": "ok"}