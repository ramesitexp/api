from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

class CalculatorInput(BaseModel):
    operand1:float 
    operand2:float 
    operation:str 

app=FastAPI()
@app.post("/calculator")
async def calculate(input:CalculatorInput):
    op=input.operation.lower()
    a=input.operand1
    b=input.operand2 

    if op=='add':
        result=a+b 
    elif op=='subtract':
        result=a-b 
    elif op=='multiply':
        result=a*b
    elif op=='devide':
        if b==0:
            raise HTTPException(
                status_code=400,detail="Division by zero is not allowed."
            )
        result=a/b 
    else:
        raise HTTPException(status_code=400,detail='Invalid operation, Use add, subtract, multiply or divide')
    return {"result":result}
