import torch

from config import MAX_NEW_TOKENS
from model.model import get_model
from model.tokenizer import get_tokenizer


def generate_response(prompt: str) -> str:
    tokenizer = get_tokenizer()
    model = get_model()
    inputs = tokenizer(prompt, return_tensors="pt", truncation=True, max_length=1024)
    with torch.no_grad():
        output = model.generate(**inputs, max_new_tokens=MAX_NEW_TOKENS, do_sample=True, temperature=0.7, top_p=0.9)
    return tokenizer.decode(output[0], skip_special_tokens=True).strip()
