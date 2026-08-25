import os
from fastapi import FastAPI, status

DATA_PATH = "C:\\Users\\ieter\\data.csv"

app = FastAPI()


@app.get("/health", status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)
def health() -> dict[str, str]:
    return {"status": "internal_error"}

