import calendar
from datetime import date
import math
from pathlib import Path
import random
import statistics
import time

print("sqrt(144):", math.sqrt(144))
print("mean     :", statistics.mean([10, 20, 30, 40]))
print("today    :", date.today().isoformat())
print("OTP demo :", random.randint(1000, 9999))
print("cwd name :", Path.cwd().name)
print("Feb 2026 days:", calendar.monthrange(2026, 2)[1])
t0 = time.time()
time.sleep(0.01)
print("Slept >0s:", (time.time() - t0) > 0)
