<<<<<<< HEAD
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="XOSOP Backend")

# ✅ CORS (important for Flutter / mobile)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # later restrict
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "XOSOP backend running"}

@app.get("/health")
def health():
    return {"status": "ok"}
=======
from fastapi import FastAPI

app = FastAPI(title="XOSOP Backend")

@app.get("/")
def root():
    return {"message": "XOSOP backend running"}

@app.get("/health")
def health():
    return {"status": "ok"}
>>>>>>> 935f3675df69456a37350128b9a24843b9538892
