import io
import torch
import torch.nn as nn
from torchvision import models, transforms
from PIL import Image
from fastapi import UploadFile

async def analyse_image(image :UploadFile):

    weights = models.MobileNet_V3_Large_Weights.DEFAULT
    model = models.mobilenet_v3_large(weights=weights)

    model.eval()

    device = torch.device("cuda" if torch.cuda.is_available() else "mps" if torch.backends.mps.is_available() else "cpu")
    model = model.to(device)

    preprocess = transforms.Compose([
        transforms.Resize(256),
        transforms.CenterCrop(224),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
    ])
    image_content = await image.read()

    img = Image.open(io.BytesIO(image_content)).convert('RGB')
   

    input_tensor = preprocess(img)

    input_batch = input_tensor.unsqueeze(0).to(device)

    with torch.no_grad():
        output = model(input_batch)

    probabilities = torch.nn.functional.softmax(output[0], dim=0)

    categories = weights.meta["categories"]

    top5_prob, top5_catid = torch.topk(probabilities, 5)

    meilleur_score = top5_prob[0].item() * 100
    meilleure_categorie = categories[top5_catid[0]]

    aliment_detecte = meilleure_categorie.split(',')[0].strip()


    return aliment_detecte