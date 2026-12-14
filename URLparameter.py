from flask import Flask
from uuid import UUID


app=Flask(__name__)

@app.route("/")
def home():
    return "print(list=[1,2,3,4,5,5])"
    # return " hello flask"
     

@app.route("/user/<name>/<id>")
def user(name,id):
    return f"user name is {name} and id is  {id}"

@app.route("/student/<name>/<int:id>")
def student(name,id):
    return f" A student name is {name} and id {id}"

@app.route("/data/<float:id>")
def data(id):
    return f" data is {id}"

#path converter
@app.route("/file/<path:file_path>")
def file(file_path):
    return file_path

#UUID unique user id converter
app.route("/stud/<uuid:user_id>")
def stud(user_id):
    return str(user_id)

if __name__=="__main__":
    app.run(debug=True) 