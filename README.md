# Student Management System API (Flask + SQLite)

## **Problem Statement:**

* Build a REST API to manage students.

* The system should:

* Store student info (id, name, age, grade)

* Support CRUD operations

* Return JSON responses

## **Requirement	Implementation**

Store student info (id, name, age, grade)	Defined in SQLAlchemy Student model
CRUD operations	Implemented with Flask routes (POST, GET, PUT, DELETE)
Return JSON responses	All routes return JSON using jsonify()
Sample Endpoints	Exactly implemented:
- GET /students
- POST /students
- GET /students/<id>
- PUT /students/<id>
- DELETE /students/<id>

⚙️ Setup Instructions

Clone this repo

git clone https://github.com/harisank14/Mindteck_Netapp_Project/student_api.git

cd student_api


Create & activate a virtual environment

py -m venv .venv
.venv\Scripts\Activate.ps1


Install dependencies

pip install -r requirements.txt


Run the Flask app

python app.py


Check API in browser

Home: http://127.0.0.1:5000/

Students: http://127.0.0.1:5000/students

>>> API Endpoints
1. List All Students
GET /students

       It returns all 30 students**

2. Add New Student
POST /students
Content-Type: application/json
{
  "name": "Ramesh",
  "age": 22,
  "grade": "B+"
}


    It adds a new student and returns JSON

3. Get Student by ID
GET /students/1


    It Returns student with ID 1

4. Update Student
PUT /students/1
Content-Type: application/json
{
  "age": 23,
  "grade": "A"
}


    It Updates student record and returns updated JSON.

5. Delete Student
DELETE /students/1


    It Deletes the student with ID 1

**Testing**

Browser → Works for GET /, GET /students, GET /students/<id>

Postman or curl → Needed for POST, PUT, DELETE

Example with curl:
# Create
curl -X POST http://127.0.0.1:5000/students \
     -H "Content-Type: application/json" \
     -d "{\"name\":\"Ramesh\",\"age\":22,\"grade\":\"B+\"}"

# Read all
curl http://127.0.0.1:5000/students

# Update
curl -X PUT http://127.0.0.1:5000/students/2 \
     -H "Content-Type: application/json" \
     -d "{\"grade\":\"A\"}"

# Delete
curl -X DELETE http://127.0.0.1:5000/students/2