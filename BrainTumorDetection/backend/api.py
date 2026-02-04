from fastapi import APIRouter, File, UploadFile, HTTPException
from fastapi.responses import JSONResponse
import torch
from torchvision import transforms
from PIL import Image
import io
import json
import os
import sys

# Import local ML modules
sys.path.append(os.path.join(os.path.dirname(__file__), 'ml'))
from ml.model import SimpleCNN
from ml.dataset import IMG_SIZE

router = APIRouter()

MODEL_PATH = "model/brain_tumor_model.pth"
HISTORY_PATH = "model/training_history.json"

model = None
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

def load_model():
    global model
    if model is None:
        if os.path.exists(MODEL_PATH):
            print(f"Loading model from {MODEL_PATH}...")
            model = SimpleCNN().to(device)
            model.load_state_dict(torch.load(MODEL_PATH, map_location=device))
            model.eval()
        else:
            print("Model not found at startup. Please train the model first.")

load_model()

# Transform for inference (must match validation transform)
transform_pipeline = transforms.Compose([
    transforms.Resize(IMG_SIZE),
    transforms.ToTensor(),
])

@router.post("/predict")
async def predict(file: UploadFile = File(...)):
    global model
    if model is None:
        load_model()
        if model is None:
            raise HTTPException(status_code=503, detail="Model not valid or not found. Train model first.")
    
    try:
        contents = await file.read()
        image = Image.open(io.BytesIO(contents)).convert('RGB')
        
        # Preprocess
        tensor_img = transform_pipeline(image).unsqueeze(0).to(device) # Batch dim
        
        # Inference
        with torch.no_grad():
            output = model(tensor_img)
            confidence = float(output.item())
        
        has_tumor = confidence > 0.5
        label = "Tumor Detected" if has_tumor else "No Tumor"
        
        return JSONResponse(content={
            "label": label,
            "confidence": confidence,
            "has_tumor": has_tumor
        })
        
    except Exception as e:
        return JSONResponse(content={"error": str(e)}, status_code=500)

@router.get("/model-metrics")
def get_metrics():
    if not os.path.exists(HISTORY_PATH):
        raise HTTPException(status_code=404, detail="Training history not found.")
    
    with open(HISTORY_PATH, 'r') as f:
        history = json.load(f)
        
    return history
