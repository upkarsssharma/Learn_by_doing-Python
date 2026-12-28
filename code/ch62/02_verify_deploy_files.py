from pathlib import Path

deploy_dir = Path(__file__).resolve().parents[2] / "deploy"
expected = ["Procfile", "render.yaml", "Dockerfile", "app.yaml"]
found = [name for name in expected if (deploy_dir / name).exists()]
print("Deploy configs ready:", found)
assert len(found) == 4, "Missing deploy template!"
