import uvicorn

from fastapi import FastAPI

app = FastAPI(title="FastAPI Health Check")


@app.get("/", tags=["root"])
def read_root():
    return {"message": "FastAPI is running"}


@app.get("/health", tags=["health"])
def health():
    return {"status": "ok"}


if __name__ == "__main__":


    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
