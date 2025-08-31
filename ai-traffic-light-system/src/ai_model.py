import torch
import torchvision.transforms as transforms
from PIL import Image

#暫時未使用，畢竟沒有真實辨識車流
def load_model(model_path):
    model = torch.load(model_path)
    model.eval()
    return model

def detect_vehicles(model, image):
    transform = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
    ])
    image_tensor = transform(image).unsqueeze(0)
    with torch.no_grad():
        predictions = model(image_tensor)
    return predictions

def process_image(image_path):
    image = Image.open(image_path)
    return image