"""Automated verification for Part I (Ch. 2-9) scripts and notebooks."""

import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent


def _run(rel: str, stdin: str = "") -> str:
    res = subprocess.run(
        [sys.executable, str(ROOT / rel)],
        input=stdin,
        capture_output=True,
        text=True,
        check=True,
    )
    return res.stdout


def test_part1_ch02() -> None:
    assert "Python version" in _run("code/ch02/01_env_check.py")
    assert "clean workspace" in _run("code/ch02/02_zen_demo.py")
    assert "Version:" in _run("solutions/ch02/ex01_check_info.py")
    assert "Status:" in _run("solutions/ch02/ex02_venv_status.py")
    assert "pip install pytest" in _run("solutions/ch02/ex03_packages_note.py")


def test_part1_ch03() -> None:
    assert "851.0" in _run("code/ch03/01_kirana_receipt.py")
    assert "Total Python keywords" in _run("code/ch03/02_types_and_keywords.py")
    assert "1,339.28" in _run("code/ch03/03_receipt_clean.py")
    assert "NoneType" in _run("solutions/ch03/ex01_profile_types.py")
    assert "63.00" in _run("solutions/ch03/ex02_chai_bill_gst.py")
    assert "class -> keyword? True" in _run("solutions/ch03/ex03_keyword_check.py")


def test_part1_ch04() -> None:
    assert "8,884.88" in _run("code/ch04/01_emi_discount.py")
    assert "a // b : 3" in _run("code/ch04/02_operators_tour.py")
    assert "With brackets   : 240" in _run("code/ch04/03_emi_clean.py")
    out1 = _run("solutions/ch04/ex01_cash_notes.py", "1850\n")
    assert "500 ke notes: 3" in out1 and "100 ke notes: 3" in out1
    assert "True" in _run("solutions/ch04/ex02_even_odd.py", "14\n")
    assert "True" in _run("solutions/ch04/ex03_discount_rule.py", "500\nyes\n")


def test_part1_ch05() -> None:
    assert "148.5 -> float" in _run("code/ch05/01_casting_demo.py")
    assert "1475.0" in _run("code/ch05/02_safe_parser.py")
    assert "1,250" in _run("code/ch05/03_casting_clean.py", "1250\n")
    assert "Sum: 425" in _run("solutions/ch05/ex01_str_sum.py")
    assert "Unique count: 3" in _run("solutions/ch05/ex02_unique_chars.py", "aabcc\n")
    assert "Rs 450" in _run("solutions/ch05/ex03_price_msg.py")


def test_part1_ch06() -> None:
    assert "Approved" in _run("code/ch06/01_loan_checker.py", "45000\n750\n10000\n")
    assert "Hold" in _run("code/ch06/01_loan_checker.py", "45000\n750\n22000\n")
    assert "Manual Review" in _run("code/ch06/01_loan_checker.py", "25000\n680\n5000\n")
    assert "Grade: A" in _run("code/ch06/02_grade_ladder.py", "78\n")
    assert "Not Eligible" in _run("code/ch06/03_loan_clean.py", "15000\n600\n")
    assert "Half" in _run("solutions/ch06/ex01_age_ticket.py", "9\n")
    assert "20%" in _run("solutions/ch06/ex02_bill_discount.py", "6000\n")
    assert "Leap year" in _run("solutions/ch06/ex03_leap_year.py", "2024\n")


def test_part1_ch07() -> None:
    assert "3   | 4,000  | 0" in _run("code/ch07/01_emi_schedule.py")
    assert "Lene jaana hai: tel" in _run("code/ch07/02_while_str_list.py")
    assert "Month 3: Paid 3,000, Left 0" in _run("code/ch07/03_balance_clean.py")
    assert "5 x 10 = 50" in _run("solutions/ch07/ex01_table.py", "5\n")
    assert "Total vowels: 6" in _run("solutions/ch07/ex02_vowel_count.py", "Chai aur code\n")
    assert "520" in _run("solutions/ch07/ex03_cart_total.py")


def test_part1_ch08() -> None:
    assert "Welcome" in _run("code/ch08/01_atm_pin.py", "1111\n4321\n")
    assert "Card block" in _run("code/ch08/01_atm_pin.py", "1\n2\n3\n")
    assert "2500" in _run("code/ch08/02_continue_pass.py")
    assert "Mil gaya: Ravi" in _run("code/ch08/03_search_else.py", "Ravi\n")
    assert "nahi mila" in _run("code/ch08/03_search_else.py", "Meera\n")
    out1 = _run("solutions/ch08/ex01_skip_multiples.py")
    assert "3" not in out1.split() and "20" in out1.split()
    assert "-3" in _run("solutions/ch08/ex02_first_negative.py")
    assert "Mon" in _run("solutions/ch08/ex03_pass_todo.py")


def test_part1_ch09_toolkit() -> None:
    out = _run(
        "code/ch09/01_bill_emi_toolkit.py",
        "1\n1000\n2\n100000\n12\n12\n3\n1260\n4\n4\n",
    )
    assert "1,050.00" in out
    assert "8,884.88" in out
    assert "315.00" in out
    assert "Dhanyavaad" in out
    assert "900.00" in _run("solutions/ch09/ex01_discount_option.py", "1000\n10\n")
    assert "6,618.56" in _run("solutions/ch09/ex02_interest_total.py", "8884.88\n12\n100000\n")
    assert "Valid choice: 2" in _run("solutions/ch09/ex03_safe_choice.py", "9\n2\n")


def test_all_notebooks_valid_and_execute() -> None:
    nbs = sorted((ROOT / "notebooks").glob("ch0*.ipynb"))
    assert len(nbs) == 9
    for nb_path in nbs:
        nb = json.loads(nb_path.read_text(encoding="utf-8"))
        assert nb["nbformat"] == 4
        for cell in nb["cells"]:
            if cell["cell_type"] == "code":
                src = "".join(cell["source"])
                if src.strip() and not src.strip().startswith("# यहाँ"):
                    exec(compile(src, f"{nb_path.name}", "exec"), {})
