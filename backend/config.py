import os

MODEL_NAME = os.getenv("TIME_MACHINE_MODEL", "google/flan-t5-small")
MAX_NEW_TOKENS = int(os.getenv("TIME_MACHINE_MAX_TOKENS", "180"))
FRONTEND_ORIGIN = os.getenv("TIME_MACHINE_FRONTEND_ORIGIN", "*")
