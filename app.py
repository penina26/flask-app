from flask import Flask


app = Flask(__name__)

@app.route("/")
def greet():
    return "Welcome to Flask"

@app.route("/about")
def get_about():
    return "This is my first Flask app"


@app.route("/contact")
def get_contact():
    return "Contact page"




