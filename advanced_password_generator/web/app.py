from flask import Flask, render_template, request
from password_utils import Options, generate_password, estimate_strength

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    password = ""
    strength = ""
    if request.method == "POST":
        length = int(request.form.get("length", 12))
        use_lower = "lowercase" in request.form
        use_upper = "uppercase" in request.form
        use_digits = "digits" in request.form
        use_symbols = "symbols" in request.form

        opts = Options(length, use_lower, use_upper, use_digits, use_symbols)
        password = generate_password(opts)
        strength = estimate_strength(password)

    return render_template("index.html", password=password, strength=strength)

if __name__ == "__main__":
    app.run(debug=True)
