from fastapi import FastAPI
from app.routers import exams,tests

app=FastAPI(title="Backend of Drill Ustad", description="Api for defence exam preparation",version="0.1.0")

app.include_router(exams.router,prefix="/api/v1")
app.include_router(tests.router,prefix="/api/v1")



@app.get("/",tags=["Health"])
def root():
    return {
        "message": "Welcome to drill ustad, your utsad for cracking defence examination"
    }



@app.get("/health",tags=["Health"])
def health_check():
    return {
        "status":"healthy"
    }