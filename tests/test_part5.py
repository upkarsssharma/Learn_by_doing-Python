"""Student verification tests for Part V (Ch. 38-42) & both Capstones."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent.parent


def test_capstone1_inventory_billing() -> None:
    res = subprocess.run(
        [sys.executable, str(ROOT / "capstones/01_inventory_billing/test_inventory.py")],
        capture_output=True,
        text=True,
        check=True,
    )
    assert "Capstone 1 tests passed!" in res.stdout


def test_capstone2_market_analyzer() -> None:
    cap2 = str(ROOT / "capstones/02_live_market_analyzer")
    sys.path.insert(0, cap2)
    try:
        import reporter  # type: ignore

        with tempfile.TemporaryDirectory() as tmp:
            summary = reporter.generate_reports(Path(tmp), live=False)
            assert summary["count"] == 6
            assert summary["top_gainer"] == "INFY"
            assert summary["top_loser"] == "TCS"
            assert (Path(tmp) / "market_report.csv").exists()
            assert (Path(tmp) / "market_summary.json").exists()
            assert (Path(tmp) / "market_summary.txt").exists()
    finally:
        sys.path.remove(cap2)


def test_part5_notebooks_valid_and_execute() -> None:
    for i in range(38, 43):
        nb_path = ROOT / "notebooks" / f"ch{i:02d}.ipynb"
        nb = json.loads(nb_path.read_text(encoding="utf-8"))
        assert nb["nbformat"] == 4
        for cell in nb["cells"]:
            if cell["cell_type"] == "code":
                src = "".join(cell["source"])
                if src.strip():
                    exec(compile(src, nb_path.name, "exec"), {})
