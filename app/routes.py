from app import app

# Let's define our routes, just like with react


@app.route("/")
@app.route("/index")
def index():
    return "Hello world!"
