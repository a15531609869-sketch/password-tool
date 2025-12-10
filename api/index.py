import string
import secrets
from flask import Flask, render_template, request


app = Flask(__name__, template_folder="../templates", static_folder=None)


def generate_password(length: int) -> str:
    """Return a random password of the given length using a safe charset."""
    charset = string.ascii_letters + string.digits + "!@#$%^&*_-"
    return "".join(secrets.choice(charset) for _ in range(length))


@app.route("/", methods=["GET", "POST"])
def index():
    password = ""
    error = ""

    if request.method == "POST":
        try:
            raw_length = request.form.get("length", "").strip()
            length = int(raw_length)
            if length < 1 or length > 128:
                raise ValueError("长度需在 1 到 128 之间")
            password = generate_password(length)
        except ValueError:
            error = "请输入 1 到 128 之间的整数长度"

    return render_template("index.html", password=password, error=error)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000, debug=True)

