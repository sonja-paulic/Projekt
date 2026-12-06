
from fastapi import FastAPI

app = FastAPI(
    title="Splitly API",
    description="API za praćenje zajedničkih troškova i plaćanja",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Dobrodošli u Splitly!",
        "status": "Aplikacija uspješno radi."
    }
