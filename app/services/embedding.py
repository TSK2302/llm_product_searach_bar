import torch
import open_clip
from PIL import Image

model, _, preprocess = open_clip.create_model_and_transforms(
    'ViT-B-32', pretrained='openai'
)
tokenizer = open_clip.get_tokenizer('ViT-B-32')


def embed_image(path):
    image = preprocess(Image.open(path)).unsqueeze(0)
    with torch.no_grad():
        return model.encode_image(image).squeeze().tolist()


def embed_text(text):
    tokens = tokenizer([text])
    with torch.no_grad():
        return model.encode_text(tokens).squeeze().tolist()