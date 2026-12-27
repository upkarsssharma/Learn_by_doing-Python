"""Student verification tests for Part III (Ch. 17-25) scripts and notebooks."""

import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent


def _run(rel: str, stdin: str = "", cwd: Path | None = None) -> str:
    res = subprocess.run(
        [sys.executable, str(ROOT / rel)],
        input=stdin,
        capture_output=True,
        text=True,
        check=True,
        cwd=cwd or ROOT,
    )
    return res.stdout


def test_part3_ch17_functions() -> None:
    assert "2360.0" in _run("code/ch17/01_tax_emi_utils.py")
    out2 = _run("code/ch17/02_local_vs_global.py")
    assert "Inside: Local Mart" in out2 and "Outside: Gupta Kirana" in out2
    assert "1000.0" in _run("code/ch17/03_simple_emi_fn.py")
    assert "81" in _run("solutions/ch17/ex01_square_fn.py")
    assert "True" in _run("solutions/ch17/ex02_is_even_fn.py")
    assert "2" in _run("solutions/ch17/ex03_counter_global.py")


def test_part3_ch18_flexible_fns() -> None:
    assert "Rs 900.00" in _run("code/ch18/01_invoice_builder.py")
    assert "Rs 1,180.00" in _run("code/ch18/02_fn_calling_fn.py")
    assert "Sum: 100" in _run("code/ch18/03_args_kwargs_demo.py")
    assert "Good morning, Ravi!" in _run("solutions/ch18/ex01_greet_default.py")
    assert "25.0" in _run("solutions/ch18/ex02_avg_args.py")
    assert "mode=UPI" in _run("solutions/ch18/ex03_tag_kwargs.py")


def test_part3_ch19_recursion_functional() -> None:
    out1 = _run("code/ch19/01_recursion_demo.py")
    assert "5! = 120" in out1 and "Nested sum: 80" in out1
    assert "1026.6" in _run("code/ch19/02_functional_tools.py")
    assert "1026.6" in _run("code/ch19/03_pipeline_clean.py")
    assert "Start!" in _run("solutions/ch19/ex01_countdown.py")
    assert "[4, 10, 16, 22]" in _run("solutions/ch19/ex02_map_double.py")
    assert "48" in _run("solutions/ch19/ex03_filter_reduce.py")


def test_part3_ch20_iter_gen() -> None:
    assert "1 2 3" in _run("code/ch20/01_custom_iterator.py")
    assert "BILL-004" in _run("code/ch20/02_generator_yield.py")
    assert "Gen  bytes:" in _run("code/ch20/03_memory_compare.py")
    assert "[2, 4, 6, 8, 10]" in _run("solutions/ch20/ex01_even_gen.py")
    assert "30" in _run("solutions/ch20/ex02_manual_next.py")
    assert "ERROR timeout" in _run("solutions/ch20/ex03_log_filter_gen.py")


def test_part3_ch21_closures_decorators() -> None:
    assert "1180.0" in _run("code/ch21/01_closures.py")
    assert "1249975000" in _run("code/ch21/02_timer_decorator.py")
    assert "Kept name: add" in _run("code/ch21/03_simple_logger_dec.py")
    assert "14 21" in _run("solutions/ch21/ex01_multiplier_closure.py")
    assert "Namaste!" in _run("solutions/ch21/ex02_banner_decorator.py")
    assert "Success on try 2!" in _run("solutions/ch21/ex03_retry_dec.py")


def test_part3_ch22_modules_stdlib() -> None:
    assert "472.0" in _run("code/ch22/01_use_package.py", cwd=ROOT / "code/ch22")
    assert "sqrt(144): 12.0" in _run("code/ch22/02_stdlib_tour.py")
    assert "6-digit OTP:" in _run("solutions/ch22/ex01_otp_gen.py")
    assert "Median: 80" in _run("solutions/ch22/ex02_stats_summary.py")
    assert "Python files here:" in _run("solutions/ch22/ex03_list_py_files.py")


def test_part3_ch23_files_pickle() -> None:
    assert "Jalebi - Rs 30" in _run("code/ch23/01_text_files.py")
    assert "Line3" in _run("code/ch23/02_file_functions.py")
    assert "'streak': 12" in _run("code/ch23/03_pickle_demo.py")
    assert "Seekh rahe hain Python!" in _run("solutions/ch23/ex01_save_read.py")
    assert "Line count: 4" in _run("solutions/ch23/ex02_count_lines.py")
    assert "[78, 84, 92]" in _run("solutions/ch23/ex03_pickle_list.py")


def test_part3_ch24_exceptions_logging() -> None:
    out1 = _run("code/ch24/01_try_except_flow.py")
    assert "Rs 300.00" in out1 and "People 0" in out1 and "valid numbers" in out1
    assert "Caught custom error:" in _run("code/ch24/02_custom_exception.py")
    res_log = subprocess.run(
        [sys.executable, str(ROOT / "code/ch24/03_logging_basics.py")],
        capture_output=True,
        text=True,
        check=True,
    )
    assert "INFO | Batch job started" in res_log.stderr
    assert "KeyError caught:" in _run("solutions/ch24/ex01_safe_dict.py")
    assert "Index range" in _run("solutions/ch24/ex02_safe_index.py")
    assert "Galat age: -5" in _run("solutions/ch24/ex03_custom_age_err.py")


def test_part3_ch25_testing() -> None:
    res = subprocess.run(
        [sys.executable, str(ROOT / "code/ch25/test_unittest_demo.py")],
        capture_output=True,
        text=True,
        check=True,
        cwd=ROOT / "code/ch25",
    )
    assert "OK" in res.stderr
    assert "Add tests passed!" in _run("solutions/ch25/ex01_add_test.py")
    res2 = subprocess.run(
        [sys.executable, str(ROOT / "solutions/ch25/ex02_unittest_even.py")],
        capture_output=True,
        text=True,
        check=True,
    )
    assert "OK" in res2.stderr
    assert "236.0" in _run("solutions/ch25/ex03_breakpoint_note.py")


def test_part3_notebooks_valid_and_execute() -> None:
    for i in range(17, 26):
        nb_path = ROOT / "notebooks" / f"ch{i:02d}.ipynb"
        nb = json.loads(nb_path.read_text(encoding="utf-8"))
        assert nb["nbformat"] == 4
        for cell in nb["cells"]:
            if cell["cell_type"] == "code":
                src = "".join(cell["source"])
                if src.strip() and not src.strip().startswith("# यहाँ"):
                    exec(compile(src, nb_path.name, "exec"), {})
