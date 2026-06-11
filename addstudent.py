from flask import Flask, jsonify, request

app = Flask(__name__)

students_list = [
    {"id": 1, "name": "James Smith", "age": 20, "college": "ABC College", "branch": "Computer Science"},
    {"id": 2, "name": "Priya Sharma", "age": 21, "college": "XYZ Institute", "branch": "Information Technology"},
    {"id": 3, "name": "Michael Chang", "age": 19, "college": "ABC College", "branch": "Data Science"},
    {"id": 4, "name": "Amina Diop", "age": 22, "college": "State University", "branch": "Electrical Engineering"},
    {"id": 5, "name": "Carlos Gomez", "age": 20, "college": "XYZ Institute", "branch": "Mechanical Engineering"}
]
@app.route('/add-student', methods=['POST'])
def add_student():
    data = request.get_json()
    if not data or not all(key in data for key in ["name", "age", "college", "branch"]):
        return jsonify({"error": "Missing required student data"}), 400
    new_id = students_list[-1]["id"] + 1 if students_list else 1
    
    new_student = {
        "id": new_id,
        "name": data["name"],
        "age": data["age"],
        "college": data["college"],
        "branch": data["branch"]
    }
    students_list.append(new_student)
    return jsonify({"message": "Student Added Successfully"}), 201

if __name__ == '__main__':
    app.run(debug=True)