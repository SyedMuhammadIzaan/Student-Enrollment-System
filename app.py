from flask import Flask, request,render_template
from data import students

app = Flask(__name__)

@app.route("/add_student_form")
def home():
    return render_template("index.html", message="Welcome to Student Enrollment System")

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
                return {"error": "Student not found."}, 404
    else:
        return {"error": "Invalid student ID. Please provide a valid integer."}, 400

@app.route("/student")
def getStudentByCourse():
    course=request.args.get("course")
    print("Course",course)
    if course:
        print("Course",course)
        for student in students:
            if student["course"] == course:
                return student
            else:
                return {"error": "Course not found."}, 404
    else:
        return {"error": "Please provide a course name."}, 400

@app.route("/add_student_form", methods=["POST"])
def addStudentForm():
    name=request.form.get("studentName")
    course=request.form.get("courseName")
    email=request.form.get("email")

    if type(name) == str and type(course) == str and type(email) == str:
        new_student = {
            "id": len(students) + 1,
            "name": name,
            "course": course,
            "email": email
        }
        students.append(new_student)
        return render_template("index.html", message="Student added successfully.", student=new_student), 201

if __name__ == "__main__":
    app.run(debug=True)