from fastapi import FastAPI

app=FastAPI(title="Backend of Drill Utsad", description="Api for defence exam preparation",version="0.1.0")


@app.get("/")
def root():
    return {
        "message": "Welcome to drill ustad, your utsad for cracking defence examination"
    }



@app.get("/health")
def health_check():
    return {
        "status":"healthy"
    }