
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "অভিনন্দন! আপনার প্রথম এপিআই সফলভাবে কাজ করছে।"}

@app.get("/status")
def status():
    return {"status": "running"}

@app.get("/hello/{name}")
def say_hello(name: str):
    return {"message": f"হ্যালো, {name}!"}

@app.get("/add/{a}/{b}")
def add(a: int, b: int):
    return {"result": a + b}    

@app.get("/subtract/{a}/{b}")
def subtract(a: int, b: int):       
    return {"result": a - b}


