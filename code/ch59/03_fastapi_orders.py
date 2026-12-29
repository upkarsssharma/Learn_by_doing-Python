from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field

app = FastAPI(title="Kirana API")


class OrderIn(BaseModel):
    item: str = Field(min_length=2)
    qty: int = Field(gt=0, le=50)
    price: float = Field(gt=0)


ORDERS: dict[int, dict] = {}


@app.post("/orders", status_code=201)
def create_order(order: OrderIn):
    oid = len(ORDERS) + 101
    ORDERS[oid] = {
        "id": oid,
        **order.model_dump(),
        "total": order.qty * order.price,
    }
    return ORDERS[oid]


@app.get("/orders/{oid}")
def get_order(oid: int):
    if oid not in ORDERS:
        raise HTTPException(
            status_code=404, detail="order not found"
        )
    return ORDERS[oid]


if __name__ == "__main__":
    c = TestClient(app)
    good = {"item": "Chai", "qty": 2, "price": 15}
    print(c.post("/orders", json=good).json())
    print(c.get("/orders/101").json())
    r = c.get("/orders/999")
    print(r.status_code, r.json())
    bad_in = {"item": "C", "qty": 0, "price": 15}
    bad = c.post("/orders", json=bad_in)
    errs = [
        f"{e['loc'][-1]}: {e['msg']}"
        for e in bad.json()["detail"]
    ]
    print(bad.status_code, errs)
