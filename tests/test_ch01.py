"""Automated checks for book scripts, line widths, and outputs."""

from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
MAX_LINE_LEN = 68


def _python_files(folder: str) -> list[Path]:
    base = ROOT / folder
    if not base.exists():
        return []
    return sorted(base.rglob("*.py"))


def test_code_lines_fit_7x9_print() -> None:
    """Every line in code/ and solutions/ must be <= 68 chars."""
    too_long: list[str] = []
    for folder in ("code", "solutions"):
        for path in _python_files(folder):
            for lineno, line in enumerate(
                path.read_text(encoding="utf-8").splitlines(), start=1
            ):
                if len(line) > MAX_LINE_LEN:
                    rel = path.relative_to(ROOT)
                    too_long.append(f"{rel}:{lineno} ({len(line)} chars)")
    assert not too_long, "Lines exceed 68 chars:\n" + "\n".join(too_long)


def test_ch01_chai_bill_output() -> None:
    script = ROOT / "code/ch01/01_chai_bill.py"
    res = subprocess.run(
        [sys.executable, str(script)],
        capture_output=True,
        text=True,
        check=True,
    )
    assert "Total bill: 35" in res.stdout


def test_ch01_salary_calculator_interactive() -> None:
    script = ROOT / "code/ch01/02_salary_calculator.py"
    res = subprocess.run(
        [sys.executable, str(script)],
        input="Asha\n42000\n15000\n",
        capture_output=True,
        text=True,
        check=True,
    )
    assert "Namaste Asha!" in res.stdout
    assert "27000" in res.stdout


def test_ch01_salary_clean_version() -> None:
    script = ROOT / "code/ch01/03_salary_clean.py"
    res = subprocess.run(
        [sys.executable, str(script)],
        input="Asha\n42000\n15000\n",
        capture_output=True,
        text=True,
        check=True,
    )
    assert "Asha" in res.stdout
    assert "27,000" in res.stdout


def test_ch01_solutions_run_cleanly() -> None:
    sol1 = ROOT / "solutions/ch01/ex01_kirana_bill.py"
    res1 = subprocess.run(
        [sys.executable, str(sol1)],
        capture_output=True,
        text=True,
        check=True,
    )
    assert "270" in res1.stdout

    sol2 = ROOT / "solutions/ch01/ex02_monthly_savings.py"
    res2 = subprocess.run(
        [sys.executable, str(sol2)],
        input="Ravi\n50000\n18000\n12000\n",
        capture_output=True,
        text=True,
        check=True,
    )
    assert "20000" in res2.stdout or "20,000" in res2.stdout

    sol3 = ROOT / "solutions/ch01/ex03_split_bill.py"
    res3 = subprocess.run(
        [sys.executable, str(sol3)],
        input="1260\n4\n",
        capture_output=True,
        text=True,
        check=True,
    )
    assert "315" in res3.stdout
