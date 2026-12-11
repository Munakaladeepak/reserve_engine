from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],   # no trailing slash
    allow_methods=["GET"],
    allow_headers=["*"],
)


@app.get("/")
def dashboard():
    return {"status": "Healthy route"}


@app.get('/health')
def health():
    return {'message': "Checking sucess"}
