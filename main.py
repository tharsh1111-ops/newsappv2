from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI(title="Newsappv2 API", version="1.0.0")


@app.get("/")
def root():
    return {"message": "Welcome to Newsappv2 API", "version": "1.0.0"}


@app.get("/health")
def health_check():
    return JSONResponse(content={"status": "healthy"}, status_code=200)


@app.get("/api/example")
def example_endpoint():
    return {
        "data": "This is an example endpoint",
        "timestamp": "2026-01-12"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
