import clip
import torch
from PIL import Image
import os

device = "cuda" if torch.cuda.is_available() else "cpu"
model, preprocess = clip.load("ViT-B/32", device=device)

def retrieve_image(query, image_folder):
    """Retrieve the most similar image to the query from folder"""
    text_inputs = clip.tokenize([query]).to(device)

    best_score = -float("inf")
    best_image_path = None

    for filename in os.listdir(image_folder):
        if filename.lower().endswith((".png", ".jpg", ".jpeg")):
            image_path = os.path.join(image_folder, filename)
            image = preprocess(Image.open(image_path)).unsqueeze(0).to(device)

            with torch.no_grad():
                image_features = model.encode_image(image)
                text_features = model.encode_text(text_inputs)

                similarity = (text_features @ image_features.T).item()
                if similarity > best_score:
                    best_score = similarity
                    best_image_path = image_path

    return best_image_path
