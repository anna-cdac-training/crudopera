from flask import Flask

app=Flask(__name__)

employees=[
    {
    "id": 1,
    "name": "John Doe",
    "city": "New York",
    "department": "Engineering"
},
{
    "id": 2,
    "name": "Jane Smith",
    "city": "Los Angeles",
    "department": "Marketing"
},
{
    "id": 3,
    "name": "Mike Johnson", 
    "city": "Chicago",
    "department": "Sales"
},
]


@app.get("/")
def home():
    return {
        "message": "Welcome to Emp Management API",
        "application": "Emp Management API",
        "version": "1.0.0"
    }
@app.get("/employees")
def get_employees():
    return employees,200

@app.get("/employees/<int:employee_id>")
def get_employee(employee_id):
    employee = next((emp for emp in employees if emp["id"] == employee_id), None)
    if employee:
        return employee, 200
    else:
        return {"message": "Employee not found"}, 404

@app.post("/employees")
def add_employee():
    from flask import request
    new_employee = request.get_json()
    new_employee["id"] = len(employees) + 1
    employees.append(new_employee)
    return new_employee, 201



if __name__=="__main__":
    app.run(debug=True)