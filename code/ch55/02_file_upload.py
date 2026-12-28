import io
from flask import Flask, jsonify, request
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 2 * 1024 * 1024
ALLOWED = {".csv", ".txt", ".json"}


@app.post("/upload")
def upload():
    f = request.files.get("file")
    if not f or not f.filename:
        return jsonify({"error": "No file"}), 400
    safe = secure_filename(f.filename)
    parts = safe.rsplit(".", 1)
    ext = ("." + parts[-1].lower()) if len(parts) == 2 else ""
    if ext not in ALLOWED:
        return jsonify({"error": "Type not allowed"}), 415
    size = len(f.read())
    return jsonify({"saved_as": safe, "bytes": size}), 200


if __name__ == "__main__":
    c = app.test_client()
    ok = c.post(
        "/upload",
        data={"file": (io.BytesIO(b"a,b\n1,2"), "../my data.csv")},
    )
    print("CSV ok :", ok.status_code, ok.get_json())
    bad = c.post(
        "/upload",
        data={"file": (io.BytesIO(b"x"), "evil.exe")},
    )
    print("EXE bad:", bad.status_code, bad.get_json())
