from app import create_app

if __name__ == "__main__":
    c = create_app("test").test_client()
    print(c.get("/health").get_json())
    print(c.get("/api/orders/").get_json())
    print(c.get("/api/orders/102").get_json())
    r = c.get("/api/orders/999")
    print(r.status_code, r.get_json())
    print(c.get("/nope").get_json())
