from flask import render_template

from app import app

# Let's define our routes, just like with react


@app.route("/")
@app.route("/index")
def index():
    user = {"username": "Superman"}
    posts = [
        {
            "author": {"username": "someGuy"},
            "body": "how do i code in python?",
        },
        {
            "author": {"username": "totally_not_a_bot"},
            "body": "FREE FINANCIAL ADVICE, CLICK HERE TO GET RICH QUICK",
        },
    ]
    return render_template("index.html", title="Home", user=user, posts=posts)
