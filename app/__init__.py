from flask import Flask

app = Flask(__name__)

# importing routes at the bottom of the file to prevent circular imports.
# should be followed whenever we follow this `app` pattern
from app import routes
