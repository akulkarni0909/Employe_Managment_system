import mysql.connector

class Database:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="company"
        )
        self.cursor = self.conn.cursor()
class Employee(Database):

    # Create
    def add_employee(self, empid, name,address,birth_date, gender,joing_date,user_id,password):
        sql = "INSERT INTO employe (empid,name,address,birth_date, gender,joing_date,user_id,password) VALUES (%s, %s,%s,%s,%s,%s,%s,%s)"
        self.cursor.execute(sql, (empid,name,address,birth_date, gender,joing_date,user_id,password))
        self.conn.commit()
        print("Employee added successfully!")

    # Read
    def show_employees(self):
        self.cursor.execute("SELECT * FROM employee")
        for row in self.cursor.fetchall():
            print(row)

    # Update
    def update_employee(self, emp_id, salary):
        sql = "UPDATE employee SET salary=%s WHERE id=%s"
        self.cursor.execute(sql, (salary, emp_id))
        self.conn.commit()
        print("Employee updated successfully!")

    # Delete
    def delete_employee(self, emp_id):
        sql = "DELETE FROM employee WHERE id=%s"
        self.cursor.execute(sql, (emp_id,))
        self.conn.commit()
        print("Employee deleted successfully!")
emp = Employee()

emp.add_employee(1,"Ashish","Baramati", "09/09/1988","Male","25/10/2024","Admin","1234")
#emp.show_employees()
#emp.update_employee(1, 35000)
#emp.delete_employee(1)
