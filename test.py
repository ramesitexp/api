from fastapi import FastAPI 

app=FastAPI()

@app.get("/xyz")
def add(a:int,b:int):
    return a+b


@app.post("/abc")
def subtract(a:int,b:int):
    return a-b

print(add(3,4))