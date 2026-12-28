from flask import Flask, render_template_string

app = Flask(__name__)
PAGE = (
    "<h1>{{ shop }}</h1><ul>"
    "{% for n, p in items %}<li>{{ n }}: Rs {{ p }}</li>"
    "{% endfor %}</ul>"
)


@app.get("/menu")
def menu():
    items = [("Chai", 15), ("Poha", 25)]
    return render_template_string(
        PAGE, shop="Chai Point Demo", items=items
    )


if __name__ == "__main__":
    html = app.test_client().get("/menu").get_data(as_text=True)
    print("HTML len:", len(html), "| snippet:", html[:58])
