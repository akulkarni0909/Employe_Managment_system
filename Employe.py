import sys
import mysql.connector

class Database:
     def __init__(self):
        self.conn = mysql.connector.connect(
            host = "localhost",
            user = "root",
            password = "",
            Database = "company" 
        )
        self.cursor = self.conn.cursor()
class Admin(Database):
    def __init__(self):
        
        user_id = "Admin"
        password = "1234"
        userid = input("Enter your user Id:")
        passw = input("Enter your Password:")
        if user_id == userid and password == passw :
            user_input = input("""
                    1.Add Employe
                    2.Get Employe Details
                    3.Add Salary
                    4.Approval leve Application
                    5.Add Admin
                    6.Contune...
                    7.Exit
                    """) 
            if user_input == "1":
                self.add_employe()
            elif user_input == "2":
                self.get_employe()
            elif user_input == "3":
                self.add_salary()
            elif user_input == "4":
                self.leve_application() 
            elif user_input == "5":
                admin_id = int(input("Enter Admin id:"))
                name = input("Enter admin Name:")
                userid = input("Enter User Id:")
                password = input("Enter Password")
                
            for i in user_input:
                print("Contune...press 6")
                if user_input == "6":
                    continue
                    print("Exit")
                if user_input == "7":
                    sys.exit()       
        else:
                    print("Encooresct userid and Password")

            
    def add_employe(self):
        self.emp_id = int(input("Enter Employe Id:"))
        self.emp_name = input("Enter Employe Name:")
        self.emp_birth_date = input("Enter Employe Birth Date:")
        self.emp_gender = input("Enter Gender:")
        self.emp_address = input("Enetr Address:")
        self.emp_joining_date = input("Enter joining Date:")

    def get_employe(self):
        print("Admin get Employe method")
        print(f"Employe ID:{self.emp_id},Employe Name:{self.emp_name},Employe Birth Date:{self.emp_birth_date},Gender:{self.emp_gender},Address:{self.emp_address},Joining Date:{self.emp_joining_date}")
    def add_salary(self):
            print("This is Employe salary Method...")
    def leve_application(self):
            print("This is Employe leave Method...")
    def add_admin(self,admin_id, name ,user_id,password):
        sql = "INSERT INTO admin(admin_id,name,userid,password)VALUES(%s,%s,%s,%s)"
        self.cursor.execute(sql, (admin_id,name,user_id,password))
        self.conn.commit()
         
        print("Employee deleted successfully!")
    


class Employe(Admin):
    def __init__(self):
    
        user_id = "Ashish"
        password = "4321"
        userid = input("Enter your userid:")
        password = input("Enter Password:")
        if user_id == userid and password == password:
            user_input = input("""
                               1.Personal Details
                               2.Salary
                               3.leve Details
                               4.Exit
                               """)
            if user_input == "1":
                self.personal_details()
            elif user_input == "2":
                self.salary_information
            elif user_input == "3":
                self.leve_status
            elif user_input == "4":
                 sys.exit()
            
            
        else:
            print("Encoorect userid and password")
            sys.exit()
    def personal_details(self):
            print("This is employe Personal details")
            super().get_employe()
    def salary_information(self):
         print("This is employe salary details")
    def leve_status(self):
         print("This is employe leve status")

#admin=Admin()
#admin.add_employe()
#emp = Employe()
#emp.personal_details()
#admin.get_employe()




 
        
    
    
def main():
    
    print("....Welcome To XYZ Pvt Ltd....")
    print("Please Login...")

    user_input= input(""" 
        1. Admin Login Press 1
        2. Employe Login Press 2
    """)

    if user_input == '1':
        admin = Admin()
        
    elif user_input == '2':
        employe = Employe()
#This is part use in only data  base useed
main()

  
  

