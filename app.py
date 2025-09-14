from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# SQLite database config
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///students.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


# ------------------ DATABASE MODEL ------------------
class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    grade = db.Column(db.String(10), nullable=False)

    def to_dict(self):
        return {"id": self.id, "name": self.name, "age": self.age, "grade": self.grade}


# ------------------ RESET + SEED DATA ------------------
def reset_and_seed_data():
    """Reset the table and insert exactly 30 Indian students"""
    db.drop_all()
    db.create_all()

    sample_students = [
        {"name": "Aarav", "age": 20, "grade": "A"},
        {"name": "Vihaan", "age": 21, "grade": "B"},
        {"name": "Vivaan", "age": 22, "grade": "C"},
        {"name": "Aditya", "age": 23, "grade": "B+"},
        {"name": "Krishna", "age": 20, "grade": "A"},
        {"name": "Ishaan", "age": 19, "grade": "C"},
        {"name": "Kabir", "age": 21, "grade": "B"},
        {"name": "Arjun", "age": 22, "grade": "A"},
        {"name": "Sai", "age": 20, "grade": "B+"},
        {"name": "Ananya", "age": 24, "grade": "A"},
        {"name": "Diya", "age": 23, "grade": "C"},
        {"name": "Myra", "age": 19, "grade": "B"},
        {"name": "Aadhya", "age": 20, "grade": "A"},
        {"name": "Anika", "age": 22, "grade": "B"},
        {"name": "Pari", "age": 21, "grade": "A"},
        {"name": "Navya", "age": 23, "grade": "C"},
        {"name": "Sara", "age": 20, "grade": "B+"},
        {"name": "Ira", "age": 22, "grade": "A"},
        {"name": "Riya", "age": 24, "grade": "B"},
        {"name": "Aarohi", "age": 21, "grade": "A"},
        {"name": "Mihir", "age": 20, "grade": "B"},
        {"name": "Rohan", "age": 22, "grade": "C"},
        {"name": "Saanvi", "age": 23, "grade": "A"},
        {"name": "Meera", "age": 19, "grade": "B+"},
        {"name": "Nisha", "age": 21, "grade": "A"},
        {"name": "Harsh", "age": 20, "grade": "C"},
        {"name": "Yash", "age": 22, "grade": "B"},
        {"name": "Tanvi", "age": 23, "grade": "A"},
        {"name": "Aditi", "age": 24, "grade": "B+"},
        {"name": "Kavya", "age": 21, "grade": "A"}
    ]

    for s in sample_students:
        student = Student(name=s["name"], age=s["age"], grade=s["grade"])
        db.session.add(student)
    db.session.commit()
    print("✅ Reset DB and inserted 30 Indian student records.")


with app.app_context():
    reset_and_seed_data()


# ------------------ ROUTES ------------------
@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Welcome to the Student Management System API"}), 200


@app.route("/students", methods=["GET"])
def get_students():
    students = Student.query.all()
    return jsonify([s.to_dict() for s in students])


@app.route("/students", methods=["POST"])
def add_student():
    data = request.json
    if not data or not all(k in data for k in ("name", "age", "grade")):
        return jsonify({"error": "Missing fields"}), 400

    student = Student(name=data["name"], age=data["age"], grade=data["grade"])
    db.session.add(student)
    db.session.commit()
    return jsonify(student.to_dict()), 201


@app.route("/students/<int:id>", methods=["GET"])
def get_student(id):
    student = Student.query.get(id)
    if not student:
        return jsonify({"error": "Student not found"}), 404
    return jsonify(student.to_dict())


@app.route("/students/<int:id>", methods=["PUT"])
def update_student(id):
    student = Student.query.get(id)
    if not student:
        return jsonify({"error": "Student not found"}), 404

    data = request.json
    if "name" in data:
        student.name = data["name"]
    if "age" in data:
        student.age = data["age"]
    if "grade" in data:
        student.grade = data["grade"]

    db.session.commit()
    return jsonify(student.to_dict())


@app.route("/students/<int:id>", methods=["DELETE"])
def delete_student(id):
    student = Student.query.get(id)
    if not student:
        return jsonify({"error": "Student not found"}), 404

    db.session.delete(student)
    db.session.commit()
    return jsonify({"message": f"Student {id} deleted"}), 200


if __name__ == "__main__":
    app.run(debug=True)
