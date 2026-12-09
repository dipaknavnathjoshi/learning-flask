from flask import Flask
import flask

app=Flask(__name__)
@app.route("/")
def home():
    return "welcome to flask to learning"

if __name__=="__main__":
    app.run(debug=True)