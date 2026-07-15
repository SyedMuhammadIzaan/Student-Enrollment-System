from flask import Flask, request
from data import students

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return "Welcome to Student Enrollment System"

@app.route("/students", methods=["GET"])
def get_students():
    return {"students": students}

@app.route("/students/<int:student_id>", methods=["GET"])
def getstudent_by_id(student_id):
    if type(student_id) == int:
        for student in students:
            if student["id"] == student_id:
                return student
    else:
        return {"error": "Invalid student ID. Please provide a valid integer."}, 400

if __name__ == "__main__":
    app.run(debug=True)