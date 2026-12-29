"""Demo of loading .env vars safely (Ch. 22 Power-Up)."""

import io
import os

from dotenv import load_dotenv

sample_env = (
    "APP_API_KEY=demo-key-123\n"
    "APP_ENV=development\n"
)
load_dotenv(stream=io.StringIO(sample_env), override=False)

print("APP_ENV     :", os.getenv("APP_ENV"))
state = "set" if os.getenv("APP_API_KEY") else "missing"
print("APP_API_KEY :", state)
