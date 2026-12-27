from pathlib import Path
import pickle
import tempfile

state = {"user": "Asha", "streak": 12, "done": [1, 2, 3]}

with tempfile.TemporaryDirectory() as tmp:
    pkl_path = Path(tmp) / "state.pkl"
    with pkl_path.open("wb") as f:
        pickle.dump(state, f)

    with pkl_path.open("rb") as f:
        loaded = pickle.load(f)

print("Loaded state:", loaded)
