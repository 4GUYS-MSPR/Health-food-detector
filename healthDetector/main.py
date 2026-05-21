from fastapi import FastAPI, File, UploadFile
from services.mobilenetv3_service import analyse_image
from services.nutrition_service import get_nutrition

app = FastAPI()


@app.post("/api/file/")
async def detect_image_composition(file :UploadFile = File(...)):
    result = await analyse_image(file)
    food_nutrition = get_nutrition(result)
    return result, food_nutrition


