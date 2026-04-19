from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET","POST"])
def index():

    result = ""

    if request.method == "POST":

        age = int(request.form.get("age"))

        if age >= 18:
            result = "Siz katta yoshdasiz"
        else:
            result = "Siz voyaga yetmagansiz"

    return render_template("index.html", result=result)

app.run(debug=True)
