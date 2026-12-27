import sys
import platform

print("Python version :", platform.python_version())
print("Executable path:", sys.executable)
in_venv = sys.prefix != sys.base_prefix
print("Inside venv?   :", in_venv)
