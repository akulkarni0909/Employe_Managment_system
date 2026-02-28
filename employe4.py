import mysql.connector
import sys

# ---------------- DATABASE CLASS ----------------
class Database:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="company"
        )
        #self.cursor = self.conn.cursor()
        self.cursor = self.conn.cursor(dictionary=True)

# ---------------- ADMIN CLASS ----------------
class Admin(Database):
    def __init__(self):
        super().__init__()
        #self.user_id = "Admin"
        #self.password = "1234"
        self.login()

    def login(self):
        userid = input("Enter Admin User ID: ")
        password = input("Enter Password: ")
        sql = "SELECT * FROM admin WHERE userid = %s AND password = %s"
        self.cursor.execute(sql,(userid,password))
        result = self.cursor.fetchone()
        if result:
            print("\nLogin Successful!")
            #print("Welcome,", result["name"])
            self.menu()
        else:
            print("Invalid ID or Password")
            sys.exit()
        
        """if userid == self.user_id and password == self.password:
            self.menu()
        else:
            print("Incorrect Admin credentials!")
            sys.exit()"""

    def menu(self):
        while True:
            choice = input("""
---------------- ADMIN MENU ----------------
1. Add Employee
2. View Employee
3. Add/Update Salary
4. Delete Employee
5. Add Admin
6. Add leave
7. levea approal
8. Exit
------------------------------------------
Enter choice: """)

            if choice == "1":
                self.add_employee()
            elif choice == "2":
                self.get_employee()
            elif choice == "3":
                self.add_salary()
            elif choice == "4":
                self.delete_employee()
            elif choice == "5":
                self.add_admin()    
            elif choice == "6":
                self.add_leave()
            elif choice == "7":
                self.leave_approval()
            elif choice == "8":
                sys.exit()
            else:
                print("Invalid choice!")

    # ---------- CREATE ----------
    def add_employee(self):
        empid = int(input("Enter Employee ID: "))
        name = input("Enter Name: ")
        birthdate = input("Enter DOB (DD-MM-YYYY): ")
        gender = input("Enter Gender: ")
        address = input("Enter Address: ")
        joingdate = input("Enter Joining Date (DD-MM-YYYY): ")
        userid = input("Enter user id:")
        password = input("Enter your Password:")

        sql = """
        INSERT INTO employe
        (empid, name, birthdate, gender, address, joingdate, userid, password)
        VALUES (%s, %s, %s, %s, %s, %s, %s,%s)
        """
        values = (empid, name, birthdate, gender, address, joingdate, userid, password)

        self.cursor.execute(sql, values)
        self.conn.commit()

        print("Employee added successfully!")
    def add_admin(self):
        admin_id = int(input("Enter Admin id :"))
        name = input("Enter Name :")
        user_id = input("Enter user id :")
        password = input("Enter password :")
        query = "INSERT INTO admin(adminid, name, userid, password)VALUES(%s,%s,%s,%s)"
        values = (admin_id, name, user_id, password)
        self.cursor.execute(query, values)
        self.conn.commit()

    # ---------- READ ----------
    def get_employee(self):
        empid = int(input("Enter Employee ID: "))

        sql = "SELECT * FROM employe WHERE empid = %s"
        self.cursor.execute(sql, (empid,))
        result = self.cursor.fetchone()
        print(result)
        

        """if result:
            print("\n----- Employee Details -----")
            print(f"ID      : {result[0]}")
            print(f"Name    : {result[1]}")
            print(f"DOB     : {result[2]}")
            print(f"Gender  : {result[3]}")
            print(f"Address : {result[4]}")
            print(f"Joining : {result[5]}")
            print(f"Salary  : {result[6]}")
            
        else:
            print("Employee not found!")
        """
    # ---------- UPDATE ----------
    def add_salary(self):
        emp_id = input("Enter Employee ID: ")
        salary = input("Enter Salary: ")

        sql = "UPDATE employees SET salary = %s WHERE emp_id = %s"
        self.cursor.execute(sql, (salary, emp_id))
        self.conn.commit()

        if self.cursor.rowcount > 0:
            print("Salary updated successfully!")
        else:
            print("Employee not found!")

    # ---------- DELETE ----------
    def delete_employee(self):
        emp_id = input("Enter Employee ID: ")

        sql = "DELETE FROM employees WHERE emp_id = %s"
        self.cursor.execute(sql, (emp_id,))
        self.conn.commit()

        if self.cursor.rowcount > 0:
            print("Employee deleted successfully!")
        else:
            print("Employee not found!")
    def add_leave(self):
        emp_id = int(input("Enter Employe Id:"))
        madical_leave = 30
        normal_leave = 20
        sql = "select empid from leave1 where empid = %s"
        self.cursor.execute(sql,(emp_id,))
        result = self.cursor.fetchone()
        if result is not None and isinstance(result, dict):
            sql = " UPDATE  leave1 set normal_leave = %s, madical_leave = %s where empid = %s"
            values = (normal_leave, madical_leave, emp_id)
            self.cursor.execute(sql, values)
            self.conn.commit()
            print(f"Record for ID {emp_id} updated successfully.")
        else:
            sql = "INSERT INTO leave1( empid, madical_leave, normal_leave)VALUES(%s,%s,%s)"
            values = (emp_id,madical_leave,normal_leave)
            self.cursor.execute(sql, values)
            self.conn.commit()
            print(f"New record for ID {emp_id} created successfully.")
        
        
       
    def leave_approval(self):
        choice = input( """1.Normal leave 
2. Madical leave:"""
                       )
        leave = int(input("Enter Number of leaves :"))
        emp = input("Enter Employe Id :")
        if choice == "1":
            sql = "SELECT normal_leave from leave1 WHERE empid = %s"
            self.cursor.execute(sql,(emp,))
            result = self.cursor.fetchone()
            if result is not None and isinstance(result, dict):
                myleave = result["normal_leave"]  # No more overload error!
                if myleave < leave:
                    print("Insufficent Normal leave!")
                else:
                    myleave1 = myleave - leave
                    sql = "UPDATE  leave1 set normal_leave =%s where empid = %s"
                    self.cursor.execute(sql,(myleave1, emp))
                    self.conn.commit()
                    print(myleave1)
        elif choice == "2":
            sql = "SELECT madical_leave from leave1 WHERE empid = %s"
            self.cursor.execute(sql,(emp,))
            result = self.cursor.fetchone()
            if result is not None and isinstance(result, dict):
                if myleave < leave:
                    print("Insufficent Normal leave!")
                else:    
                    myleave = result["madical_leave"]  # No more overload error!
                    myleave1 = myleave - leave
                    sql = "UPDATE  leave1 set madical_leave = %s where empid = %s "
                    self.cursor.execute(sql,(myleave1, emp))
                    self.conn.commit()
                    print(myleave1)
           
            else:
                print(" Employee Not Found... ")


# ---------------- EMPLOYEE CLASS ----------------
class Employee(Admin,Database):
    def __init__(self):
        #super().__init__()
        #self.emp_user_id = "Ashish"
        #self.emp_password = "4321"
        super().__init__()
        self.login()
        

    def login(self):
        #self.user_id = "Ashish"
        #self.password = "4321"
        emp_userid = input("Enter Employee User ID: ")
        emp_passw = input("Enter Password: ")
        sql = "SELECT * FROM employe WHERE userid = %s AND password = %s"
        self.cursor.execute(sql,(emp_userid,emp_passw) )
        result =self.cursor.fetchone()
        if result is not None and isinstance(result, dict):
            print(result['userid'], result['password'])
            print("\nLogin Successful!")
            #print("Welcome,", result["name"])
            self.menu()
        else:
            print("Invalid ID or Password")
            sys.exit()
       

        #if emp_userid == self.emp_user_id and emp_passw == self.emp_password:
        #    self.menu()
        #else:
        #    print("Incorrect Employee credentials!")
        #    sys.exit()

    def menu(self):
        while True:
            choice = input("""
-------------- EMPLOYEE MENU --------------
1. Personal Details
2. Salary
3. leave Status
4. Exit
-----------------------------------------
Enter choice: """)

            if choice == "1":
                self.personal_details()
            elif choice == "2":
                self.salary_information()
            elif choice == "3":
                self.leave_status()
            elif choice == "4":
                sys.exit()
            else:
                print("Invalid choice!")

    def personal_details(self):
        super().get_employee()
        """empid = int(input("Enter Your Employee ID: "))

        sql = "SELECT * FROM employe WHERE empid = %s"
        self.cursor.execute(sql, (empid,))
        result = self.cursor.fetchone()
        print(result)
        
        
        if result:
            print("\n----- Your Details -----")
            print(f"ID      : {result[0]}")
            print(f"Name    : {result[1]}")
            print(f"DOB     : {result[2]}")
            print(f"Gender  : {result[3]}")
            print(f"Address : {result[4]}")
            print(f"Joining : {result[5]}")
        else:
            print("Record not found!")
        """
    def salary_information(self):
        emp_id = input("Enter Your Employee ID: ")

        sql = "SELECT salary FROM employees WHERE emp_id = %s"
        self.cursor.execute(sql, (emp_id,))
        result = self.cursor.fetchone()
        result = dict()

        if result:
            print("Your Salary:",result[0])
        else:
            print("Record not found!")
    def leave_status(self):
        emp_id = int(input("Enter Your Employe Id:"))
        sql = "select normal_leave, madical_leave from leave1 where empid = %s"
        self.cursor.execute(sql, (emp_id,))
        result = self.cursor.fetchone()
        if result:
            print("Your leave Balance is :", result)
        else:
            print("Record not Found!")

# ---------------- MAIN FUNCTION ----------------
def main():
    print("===== Welcome To XYZ Pvt Ltd =====")

    choice = input("""
1. Admin Login
2. Employee Login
Enter choice: """)

    if choice == "1":
        Admin()
    elif choice == "2":
        Employee()
    else:
        print("Invalid choice!")

main()
