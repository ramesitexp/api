from fastapi import FastAPI,HTTPException
from fastapi.exceptions import RequestValidationError
from pydantic import BaseModel,ValidationError,conint

app=FastAPI()

class MultiplyInput(BaseModel):
    a:int
    b:int 

@app.post("/multiply")
async def multiply(inputs:MultiplyInput):
    return {"result":inputs.a*inputs.b}
