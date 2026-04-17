from flask import render_template

from app import app

# Let's define our routes, just like with react


@app.route("/")
@app.route("/index")
def index():
    user = {"username": "Superman"}
    return render_template("index.html", title="Home", user=user)
