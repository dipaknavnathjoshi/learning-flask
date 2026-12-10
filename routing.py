from flask import Flask

app=Flask(__name__)

@app.route('/')
def home():
    return "Hello, World!"

@app.route("/users")
def users():
    return "This is the users page."

@app.route("/user/<name>")
def user(name):
    return f"This is the user page for {name}."

@app.route("/student/<name>/<courese>")
def student(name,courese):
    return f"this is student page for {name} and {courese}"


if __name__ == "__main__":
    app.run(debug=True)