from flask import Flask, jsonify

app = Flask(__name__)
students_list = [
    {"id": 1, "name": "James Smith", "age": 20, "college": "ABC College", "branch": "Computer Science"},
    {"id": 2, "name": "Priya Sharma", "age": 21, "college": "XYZ Institute", "branch": "Information Technology"},
    {"id": 3, "name": "Michael Chang", "age": 19, "college": "ABC College", "branch": "Data Science"},
    {"id": 4, "name": "Amina Diop", "age": 22, "college": "State University", "branch": "Electrical Engineering"},
    {"id": 5, "name": "Carlos Gomez", "age": 20, "college": "XYZ Institute", "branch": "Mechanical Engineering"}
]
@app.route('/students/<int:student_id>', methods=['GET'])
def get_student_by_id(student_id):
    for student in students_list:
        if student["id"] == student_id:
            return jsonify(student), 200
    return jsonify({"error": "Student not found"}), 404

if __name__ == '__main__':
    app.run(debug=True)