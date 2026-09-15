from functools import lru_cache

from transformers import AutoModelForSeq2SeqLM

from config import MODEL_NAME

@lru_cache(maxsize=1)
def get_model():
    return AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)
