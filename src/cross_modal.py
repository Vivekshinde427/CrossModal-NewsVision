import torch
import clip
from PIL import Image

device = "cuda" if torch.cuda.is_available() else "cpu"
model, preprocess = clip.load("ViT-B/32", device=device)

def compute_text_embedding(text):
    return model.encode_text(clip.tokenize([text]).to(device))

def compute_image_embedding(image_path):
    image = preprocess(Image.open(image_path)).unsqueeze(0).to(device)
    return model.encode_image(image)

def similarity_score(text_embedding, image_embedding):
    return (text_embedding @ image_embedding.T).item()
