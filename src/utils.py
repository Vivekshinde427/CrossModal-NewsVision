import pandas as pd
import os

def load_articles(csv_path):
    return pd.read_csv(csv_path)

def get_image_paths(folder_path):
    return [os.path.join(folder_path, f) for f in os.listdir(folder_path) if f.endswith(".jpg")]
