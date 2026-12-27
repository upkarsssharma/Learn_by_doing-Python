"""Student smoke tests for Part VI (Ch. 43–52): Data Toolkit & Viz."""

from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent


def _run(rel: str) -> str:
    proc = subprocess.run(
        [sys.executable, str(ROOT / rel)],
        capture_output=True, text=True, check=True,
    )
    return proc.stdout


def test_numpy_advance_1():
    out = _run("code/ch43/01_reshape_broadcast.py")
    assert "Shape: (3, 4)" in out
    assert "[1000 2600 4200]" in out
    assert "[91, 84, 95]" in _run("code/ch43/02_fancy_bool_index.py")


def test_numpy_advance_2():
    out = _run("code/ch44/01_stack_view_copy.py")
    assert "base after view edit: [99, 20, 30, 40]" in out
    assert "copy untouched      : [10, 20]" in out
    assert "nanmean: 20.0" in _run("code/ch44/02_linalg_rng_where.py")


def test_pandas_advance_1_to_4():
    assert "1017" in _run("code/ch45/01_loc_filter_assign.py")
    assert "category" in _run("code/ch45/02_str_apply_cat.py")
    assert "1894.50" in _run("code/ch46/01_groupby_transform.py")
    assert "Pivot Table:" in _run("code/ch46/02_pivot_crosstab_melt.py")
    assert "Central    126" in _run("code/ch47/01_merge_concat.py")
    assert "Missing" in _run("code/ch47/02_missing_strategies.py")
    assert "roll3" in _run("code/ch48/01_datetime_rolling.py")
    assert "MultiIndex sample:" in _run("code/ch48/02_multiindex_perf.py")


def test_visualization_libraries():
    assert "ch49_city_bar.png" in _run("code/ch49/01_bar_line_save.py")
    assert "ch49_subplots.png" in _run("code/ch49/02_subplots_hist.py")
    assert "ch50_boxplot.png" in _run("code/ch50/01_stat_plots.py")
    assert "corr shape: (4, 4)" in _run("code/ch50/02_heatmap_corr.py")
    assert "ch51_plotly_bar.html" in _run("code/ch51/01_plotly_bar_hover.py")
    assert "traces: 3" in _run("code/ch51/02_plotly_scatter.py")
    assert "ch52_bokeh_bar.html" in _run("code/ch52/01_bokeh_bar_hover.py")
    assert "ch52_bokeh_layout.html" in _run("code/ch52/02_bokeh_layout.py")


def test_part6_solutions():
    assert "Centered:" in _run("solutions/ch43/ex01_matrix_norm.py")
    assert "990.0" in _run("solutions/ch44/ex01_dot_and_where.py")
    assert "648.0" in _run("solutions/ch45/ex01_top_orders.py")
    assert "Chai        90" in _run("solutions/ch46/ex01_prod_summary.py")
    assert "Tier-2    161" in _run("solutions/ch47/ex01_merge_tier.py")
    assert "Monday      81" in _run("solutions/ch48/ex01_weekday_sales.py")
    assert "True" in _run("solutions/ch49/ex01_daily_line.py")
    assert "True" in _run("solutions/ch50/ex01_violin.py")
    assert "True" in _run("solutions/ch51/ex01_plotly_box.py")
    assert "True" in _run("solutions/ch52/ex01_bokeh_line.py")
