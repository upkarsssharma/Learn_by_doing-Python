from pathlib import Path
import pickle
import tempfile

scores = [78, 84, 92]
with tempfile.TemporaryDirectory() as tmp:
    p = Path(tmp) / "scores.pkl"
    with p.open("wb") as f:
        pickle.dump(scores, f)
    with p.open("rb") as f:
        print("Restored:", pickle.load(f))
