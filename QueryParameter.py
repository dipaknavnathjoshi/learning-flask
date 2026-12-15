from flask import Flask , request

app=Flask(__name__)

@app.route("/")
def Home():
    return "Home page"

@app.route("/student")
def student():
    name=request.args.get("name","None")
    course=request.args.get("course","Unkwon")
    RollNo=(request.args.get("RollNo","NA"))
    
    return f"{name} is student and its course is {course} roll number is {RollNo}"

if __name__=="__main__":
    app.run(debug=True)