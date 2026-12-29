"""Smoke tests for all Edition 2.0 Power-Up, Deep-Dive & Capstone Extension scripts."""

from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent

SCRIPTS = [
    "code/ch14/04_enumerate_zip.py",
    "code/ch14/05_collections_walrus.py",
    "code/ch16/04_match_commands.py",
    "code/ch16/05_match_dicts.py",
    "code/ch18/04_type_hints.py",
    "code/ch22/04_datetime_ist.py",
    "code/ch22/05_dotenv_demo.py",
    "code/ch28/04_dataclass_product.py",
    "code/ch29/04_join_rowfactory.py",
    "code/ch29/05_transaction_rollback.py",
    "mini_projects/01_expense_tracker/cli.py",
    "code/ch31/03_sqlalchemy_orm.py",
    "code/ch33/03_http_fake_api.py",
    "code/ch37/04_race_lock.py",
    "code/ch37/05_thread_pool.py",
    "code/ch37/06_asyncio_gather.py",
    "code/ch56/kirana_api/run_demo.py",
    "code/ch57/03_password_hash.py",
    "code/ch57/04_jwt_login.py",
    "code/ch59/03_fastapi_orders.py",
    "capstones/01_inventory_billing/extend_coupons.py",
    "capstones/02_live_market_analyzer/extend_pool_benchmark.py",
]


def test_all_edition2_scripts_run():
    for rel in SCRIPTS:
        script = ROOT / rel
        assert script.exists(), f"Missing {rel}"
        res = subprocess.run(
            [sys.executable, str(script)],
            cwd=str(script.parent),
            capture_output=True,
            text=True,
            timeout=30,
        )
        assert res.returncode == 0, f"{rel} failed:\n{res.stderr}"
        assert res.stdout.strip(), f"{rel} produced empty stdout"


def test_capstone1_coupons():
    sys.path.insert(0, str(ROOT / "capstones" / "01_inventory_billing"))
    import extend_coupons as ec

    assert ec.apply_coupon(1000, "DIWALI10") == 900.0
    assert ec.apply_coupon(1000, None) == 1000.0
    try:
        ec.apply_coupon(1000, "NOPE")
        raise AssertionError("Expected InvalidCouponError")
    except ec.InvalidCouponError:
        pass
    assert ec.GSTSlab("Food", 0.05).rate == 0.05


def test_kirana_api_multifile_app():
    sys.path.insert(0, str(ROOT / "code" / "ch56" / "kirana_api"))
    from app import create_app

    client = create_app("test").test_client()
    assert client.get("/health").get_json() == {"ok": True, "testing": True}
    assert len(client.get("/api/orders/").get_json()) == 2
    assert client.get("/api/orders/999").status_code == 404
    assert client.get("/nope").get_json() == {"error": "not found"}


def test_wsgi_example_health():
    sys.path.insert(0, str(ROOT / "deploy"))
    import wsgi_example

    r = wsgi_example.app.test_client().get("/health")
    assert r.status_code == 200
    assert r.get_json()["status"] == "ok"
