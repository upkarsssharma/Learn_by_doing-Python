"""Student verification tests for Part II (Ch. 10-16) scripts and notebooks."""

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


def test_part2_ch10_strings() -> None:
    assert "Asha Sharma" in _run("code/ch10/01_clean_customer.py")
    assert "14,250.50" in _run("code/ch10/02_format_compare.py")
    assert "UPI paid Rs 499" in _run("code/ch10/03_sms_clean.py")
    assert "******3210" in _run("solutions/ch10/ex01_mask_phone.py", "9876543210\n")
    assert "Palindrome hai!" in _run("solutions/ch10/ex02_palindrome.py", "Level\n")
    assert "learn-python-in-hindi" in _run("solutions/ch10/ex03_slug_maker.py")


def test_part2_ch11_lists() -> None:
    assert "['aata', 'dal', 'chai']" in _run("code/ch11/01_shopping_cart.py")
    assert "orig: [1, 2, 3]" in _run("code/ch11/02_list_ops_alias.py")
    assert "Total: Rs 920" in _run("code/ch11/03_cart_clean.py")
    assert "Total: 3" in _run("solutions/ch11/ex01_todo_ops.py")
    assert "[95, 92, 88]" in _run("solutions/ch11/ex02_top3_marks.py")
    assert "[3, 1, 2, 4]" in _run("solutions/ch11/ex03_remove_dups_order.py")


def test_part2_ch12_tuples() -> None:
    out1 = _run("code/ch12/01_txn_records.py")
    assert "Single  : tuple" in out1 and "Not tup : str" in out1
    assert "Count 20: 2" in _run("code/ch12/02_tuple_ops_methods.py")
    assert "4,150" in _run("code/ch12/03_list_of_tuples.py")
    assert "a = 25, b = 10" in _run("solutions/ch12/ex01_swap.py")
    assert "26.2183" in _run("solutions/ch12/ex02_city_coords.py")
    assert "(10, 25, 30)" in _run("solutions/ch12/ex03_update_via_list.py")


def test_part2_ch13_sets() -> None:
    assert "Unique numbers: 3" in _run("code/ch13/01_dedup_contacts.py")
    assert "['Neha', 'Ravi']" in _run("code/ch13/02_set_operations.py")
    assert "Subset?    : True" in _run("code/ch13/03_frozenset_roles.py")
    assert "['Amit', 'Neha']" in _run("solutions/ch13/ex01_common_friends.py")
    assert "['dal', 'sugar']" in _run("solutions/ch13/ex02_missing_items.py")
    assert "Book notes ready" in _run("solutions/ch13/ex03_frozen_key.py")


def test_part2_ch14_dicts() -> None:
    assert "Not Assigned" in _run("code/ch14/01_account_ledger.py")
    assert "Popped dal: 15" in _run("code/ch14/02_dict_iteration.py")
    assert "'chai': 3" in _run("code/ch14/03_word_freq.py")
    assert "Not found" in _run("solutions/ch14/ex01_phonebook.py", "Kiran\n")
    assert "82.00" in _run("solutions/ch14/ex02_avg_marks.py")
    assert "'samosa': 22" in _run("solutions/ch14/ex03_merge_prices.py")


def test_part2_ch15_comp_assert() -> None:
    assert "[1080.0, 2250.0]" in _run("code/ch15/01_comprehensions.py")
    assert "Saare assert checks pass!" in _run("code/ch15/02_assert_checks.py")
    assert "['Aata', 'Dal', 'Chai']" in _run("code/ch15/03_clean_pipeline.py")
    assert "[4, 16, 36, 64, 100]" in _run("solutions/ch15/ex01_squares.py")
    assert "'python': 6" in _run("solutions/ch15/ex02_len_dict.py")
    assert "Valid age: 25" in _run("solutions/ch15/ex03_assert_age.py", "25\n")


def test_part2_ch16_regex() -> None:
    assert "+91-9876543210" in _run("code/ch16/01_regex_basics.py")
    out2 = _run("code/ch16/02_form_validator.py")
    assert "wrong@email            -> False" in out2
    assert "5123456789             -> False" in out2
    assert "Bill No: 1042 Amount: Rs 500" in _run("code/ch16/03_clean_spaces.py")
    assert "True" in _run("solutions/ch16/ex01_pin_check.py", "474001\n")
    assert "False" in _run("solutions/ch16/ex01_pin_check.py", "012345\n")
    assert "help@demo.com" in _run("solutions/ch16/ex02_extract_emails.py")
    assert "OTP is ****** for order ****" in _run("solutions/ch16/ex03_redact_digits.py")


def test_part2_notebooks_valid_and_execute() -> None:
    for i in range(10, 17):
        nb_path = ROOT / "notebooks" / f"ch{i:02d}.ipynb"
        nb = json.loads(nb_path.read_text(encoding="utf-8"))
        assert nb["nbformat"] == 4
        for cell in nb["cells"]:
            if cell["cell_type"] == "code":
                src = "".join(cell["source"])
                if src.strip() and not src.strip().startswith("# यहाँ"):
                    exec(compile(src, nb_path.name, "exec"), {})
