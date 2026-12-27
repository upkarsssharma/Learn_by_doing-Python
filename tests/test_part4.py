"""Student verification tests for Part IV (Ch. 26-37) & 3 Mini-Projects."""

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
        cwd=ROOT,
    )
    return res.stdout


def test_part4_oop_ch26_to_ch28() -> None:
    assert "Bharat Demo Bank" in _run("code/ch26/01_bank_account.py")
    assert "Copy   : Basmati Rice 450.0" in _run("code/ch26/02_constructors.py")
    assert "True" in _run("solutions/ch26/ex01_student_cls.py")
    assert "Upkar Sharma" in _run("solutions/ch26/ex02_book_cls.py")
    assert "a: 10 | b: 20" in _run("solutions/ch26/ex03_copy_account.py")

    assert "11000.0" in _run("code/ch27/01_encapsulation_inherit.py")
    assert "Card paid Rs 1,200" in _run("code/ch27/02_multiple_poly_abs.py")
    assert "wheels: 2" in _run("solutions/ch27/ex01_vehicle_inherit.py")
    assert "Bhau!" in _run("solutions/ch27/ex02_poly_speak.py")
    assert "25" in _run("solutions/ch27/ex03_abstract_shape.py")

    out28 = _run("code/ch28/01_invoice_domain.py")
    assert "INV-101: Rs 1,050.00" in out28 and "Equal?: True" in out28
    assert "77.0 F" in _run("solutions/ch28/ex01_temp_property.py")
    assert "True" in _run("solutions/ch28/ex02_static_helper.py")
    assert "equal?: True" in _run("solutions/ch28/ex03_dunder_eq.py")


def test_part4_dbs_and_mp1() -> None:
    assert "Table deleted" in _run("code/ch29/01_sqlite_crud.py")
    assert "98111" in _run("solutions/ch29/ex01_contacts_db.py")
    assert "155" in _run("solutions/ch29/ex02_update_price.py")
    assert "[(1, 'ok')]" in _run("solutions/ch29/ex03_delete_row.py")

    assert "('Food', 240.0)" in _run("solutions/ch30/ex01_demo_run.py")
    assert "After delete: []" in _run("code/ch31/01_mysql_or_sqlite.py")
    assert "mysql.connector ready?:" in _run("solutions/ch31/ex01_check_driver.py")


def test_part4_formats_apis_and_mp2() -> None:
    assert "Samosa -> 100" in _run("code/ch32/01_csv_module.py")
    assert "Total rows: 6" in _run("code/ch32/02_csv_pandas.py")
    assert "Loaded paid: True" in _run("code/ch32/03_json_demo.py")
    assert "360" in _run("solutions/ch32/ex01_dict_to_json.py")
    assert "Indore" in _run("solutions/ch32/ex02_json_to_dict.py")
    assert "Coffee,30" in _run("solutions/ch32/ex03_write_csv.py")

    assert "Asha Sharma" in _run("code/ch33/01_api_client.py")
    assert "OK (success)" in _run("solutions/ch33/ex01_status_check.py")
    assert "24.5" in _run("solutions/ch33/ex02_parse_nested.py")

    out_mp2 = _run("solutions/ch34/ex01_all_cities.py")
    assert "Gwalior Weather" in out_mp2 and "Mumbai Weather" in out_mp2


def test_part4_data_mp3_and_threading() -> None:
    assert "118.0" in _run("code/ch35/01_array_numpy.py")
    out35 = _run("code/ch35/02_pandas_sales.py")
    assert "Mumbai" in out35 and "480" in out35
    assert "450.0" in _run("solutions/ch35/ex01_numpy_discount.py")
    assert "Coffee" in _run("solutions/ch35/ex02_pandas_series.py")

    assert "Clean rows: 5 | Total: 1130.0" in _run("solutions/ch36/ex01_run_cleaner.py")
    assert "Mumbai: done" in _run("code/ch37/01_threads_basic.py")
    assert "API-2 finished" in _run("code/ch37/02_thread_class.py")
    assert "Task B ok" in _run("solutions/ch37/ex01_two_tasks.py")


def test_part4_notebooks_valid_and_execute() -> None:
    for i in range(26, 38):
        nb_path = ROOT / "notebooks" / f"ch{i:02d}.ipynb"
        nb = json.loads(nb_path.read_text(encoding="utf-8"))
        assert nb["nbformat"] == 4
        for cell in nb["cells"]:
            if cell["cell_type"] == "code":
                src = "".join(cell["source"])
                if src.strip() and not src.strip().startswith("# यहाँ"):
                    exec(compile(src, nb_path.name, "exec"), {})
