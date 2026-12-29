"""Demo of loading .env variables safely via python-dotenv (Ch. 22 Power-Up)."""

import io
import os

from dotenv import load_dotenv

sample_env = "APP_API_KEY=demo-key-123\nAPP_ENV=development\n"
load_dotenv(stream=io.StringIO(sample_env), override=False)

print("APP_ENV     :", os.getenv("APP_ENV"))
print("APP_API_KEY :", "set" if os.getenv("APP_API_KEY") else "missing")
