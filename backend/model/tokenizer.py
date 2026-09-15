from functools import lru_cache

from transformers import AutoTokenizer

from config import MODEL_NAME

@lru_cache(maxsize=1)
def get_tokenizer():
    return AutoTokenizer.from_pretrained(MODEL_NAME)
