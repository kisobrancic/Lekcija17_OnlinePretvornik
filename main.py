from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/calculate", methods=["POST"])
def calculate():
    kilometers = request.form.get("km")
    kilometers = float(kilometers.replace(",","."))

    miles = kilometers * 0.621371

    return render_template("index.html", kilometers=kilometers, miles=miles)

if __name__ == "__main__":
    app.run()