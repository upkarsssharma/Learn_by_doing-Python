"""pytest & standalone checks for Capstone 1."""

from pathlib import Path
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from billing import (
    create_invoice,
    export_inventory_csv,
    export_invoice_json,
)
from db import connect_sqlite, get_product, upsert_product
from models import Product


def test_invoice_deducts_stock_and_exports() -> None:
    conn = connect_sqlite(":memory:")
    upsert_product(conn, Product("SKU1", "Rice", 400, 10))
    upsert_product(conn, Product("SKU2", "Tea", 200, 5))

    cart = [("SKU1", 2), ("SKU2", 1)]
    inv = create_invoice(conn, "INV-1", "Ravi", cart, gst_rate=5.0)
    assert inv["subtotal"] == 1000.0
    assert inv["gst"] == 50.0
    assert inv["total"] == 1050.0
    assert get_product(conn, "SKU1").stock == 8
    assert get_product(conn, "SKU2").stock == 4

    with tempfile.TemporaryDirectory() as tmp:
        cpath = export_inventory_csv(conn, Path(tmp) / "inv.csv")
        jpath = export_invoice_json(inv, Path(tmp) / "inv.json")
        assert cpath.exists() and "SKU1" in cpath.read_text("utf-8")
        jtxt = jpath.read_text("utf-8")
        assert jpath.exists() and "INV-1" in jtxt
    conn.close()


def test_low_stock_rejected() -> None:
    conn = connect_sqlite(":memory:")
    upsert_product(conn, Product("SKU1", "Oil", 150, 1))
    try:
        create_invoice(conn, "INV-2", "Neha", [("SKU1", 5)])
        raise AssertionError("Should have raised ValueError")
    except ValueError as err:
        assert "Low stock" in str(err)
    conn.close()


if __name__ == "__main__":
    test_invoice_deducts_stock_and_exports()
    test_low_stock_rejected()
    print("Capstone 1 tests passed!")
