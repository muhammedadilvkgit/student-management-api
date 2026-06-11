from flask import Flask, jsonify

app = Flask(__name__)
students_list = [
    {"id": 1, "name": "James Smith", "age": 20, "college": "ABC College", "branch": "Computer Science"},
    {"id": 2, "name": "Priya Sharma", "age": 21, "college": "XYZ Institute", "branch": "Information Technology"},
    {"id": 3, "name": "Michael Chang", "age": 19, "college": "ABC College", "branch": "Data Science"},
    {"id": 4, "name": "Amina Diop", "age": 22, "college": "State University", "branch": "Electrical Engineering"},
    {"id": 5, "name": "Carlos Gomez", "age": 20, "college": "XYZ Institute", "branch": "Mechanical Engineering"}
]
@app.route('/students', methods=['GET'])
def get_all_students():
    return jsonify(students_list), 200

if __name__ == '__main__':
    app.run(debug=True)