from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index2.html")

@app.route("/calculate", methods = ["POST"])
def calculate():
    kilometres = request.form.get("km")
    kilometres = float(kilometres.replace(",","."))

    miles = kilometres * 0.621371

    return render_template("index2.html", kilometres=kilometres, miles=miles)



if __name__ == "__main__":
    app.run()