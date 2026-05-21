from fastapi import FastAPI, File, UploadFile

app = FastAPI()


@app.post("/api/image/")
def detect_food_composition():
    ...


