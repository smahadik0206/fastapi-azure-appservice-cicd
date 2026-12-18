from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="FastAPI CI/CD Demo",
    description="A sample FastAPI application deployed to Azure App Service with GitHub Actions.",
    version="1.0.0",
)


class NumberRequest(BaseModel):
    number: int


@app.get("/")
async def root():
    return {"status": "success", "message": "FastAPI is running on Azure App Service!"}


@app.get("/health")
async def health():
    return {"status": "healthy"}
    
@app.get("/hello")
async def hello():
    return {"status": "Welcome to FastAPI!! YASH"}

@app.post("/reverse-number")
async def reverse_number(payload: NumberRequest):
    number = payload.number

    reversed_number = int(str(abs(number))[::-1])

    if number < 0:
        reversed_number = -reversed_number

    return {
        "original_number": number,
        "reversed_number": reversed_number
    }



if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000)
