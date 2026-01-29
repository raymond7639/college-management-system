# College Management System (CLI)
# Language: Python
# Database: MySQL
# Author: Vishal Singh



import mysql.connector as mysql
db = mysql.connect(host="localhost",user="root",password="",database="college")
command_handler = db.cursor(buffered=True)



def admin_session():
    print("\n╔" + "═" * 56 + "╗")
    print("║" + "ADMIN DASHBOARD".center(56) + "║")
    print("║" + "System Administration Panel".center(56) + "║")
    print("╠" + "═" * 56 + "╣")
    while 1:
        print("")
        print("[1] ➕ Register New Student")
        print("[2] ➕ Register New Teacher")
        print("[3]  🗑 Delete existing Student")
        print("[4]  🗑 Delete existing Teacher")
        print("[5] 🔒 Logout")
        
        user_option = input(str("\n➤ Select option: "))

        if user_option == "1":
            print("")
            print("Registering New Student...........")
            print("")
            username = input(str("Enter Student's Username : "))
            password = input(str("Enter Student's Password : "))
            query_vals = (username,password)
            command_handler.execute("INSERT INTO users(username,password,privilage) VALUES(%s,%s,'student')",query_vals)
            db.commit()
            print("")
            print(username + "  has been registered as a student ✅")
        elif user_option == "2":
            print("")
            print("Registering New Teacher............")
            print("")
            username = input(str("Enter Teacher's Username : "))
            password = input(str("Enter Teacher's Password : "))
            query_vals = (username,password)
            command_handler.execute("INSERT INTO users(username,password,privilage) VALUES(%s,%s,'teacher')",query_vals)
            db.commit()
            print("")
            print(username + "  has been registered as a teacher✅.")
        elif user_option == "3":
            print("")
            print("Deleting existing Student...........")
            print("")
            username = input(str("Enter Student's Username : "))
            query_vals = (username,'student')
            command_handler.execute("DELETE FROM users WHERE username = %s AND privilage = %s ",query_vals)
            db.commit()
            if command_handler.rowcount < 1 :
                print("")
                print("User not found ⚠️⚠️⚠️")
            else:
                print("")
                print(username + " has been deleted ✅ ")
        elif user_option == "4":
            print("")
            print("Deleting existing Teacher..........")
            username = input(str("Enter Teacher's Username : "))
            query_vals = (username,'teacher')
            command_handler.execute("DELETE FROM users WHERE username = %s AND privilage = %s ",query_vals)
            db.commit()
            if command_handler.rowcount < 1 :
                print("")
                print("User not found ⚠️⚠️⚠️")
            else:
                print("")
                print(username + " has been deleted ✅ ")
        elif user_option == "5":
            break
        else:
            print("Not a valid⚠️⚠️⚠️ Option")

def teacher_session():
    print("\n╔" + "═" * 56 + "╗")
    print("║" + "TEACHER DASHBOARD".center(56) + "║")
    print("║" + "Attendance Management System".center(56) + "║")
    print("╠" + "═" * 56 + "╣")
    while 1:
        print("")
        print("[1] 📝 Mark student register")
        print("[2] 📄 View register")
        print("[3] 🔒 Logout")
        
        user_option = input(str("\n➤ Select option: "))

        if user_option == "1":
            print("")
            print("📝 Marking Student Register.......")
            print("")
            command_handler.execute("SELECT username FROM users WHERE privilage = 'student'")
            records = command_handler.fetchall()
            date    = input(str("DATE : DD/MM/YYYY :"))
            for record in records:
                record = str(record).replace("'","")
                record = str(record).replace(",","")
                record = str(record).replace("(","")
                record = str(record).replace(")","")
                # Present | Absent | Late
                status = input(str("Status for " + str(record) + " P/A/L :"))
                query_vals = (str(record),date,status)
                command_handler.execute("INSERT INTO attendance(username, date, status) VALUES(%s,%s,%s)",query_vals)
                db.commit()
                print(record + " marked as " + status )
        elif user_option == "2":
            print("")
            print("Viewing all Students Register.........")
            print("")
            command_handler.execute("SELECT username, date, status FROM attendance ")
            records = command_handler.fetchall()
            for record in records:
                print(record)
        elif user_option == "3":
            break
        else:
            print("Not a valid ⚠️ Option")

def student_session(username):
    print("\n╔" + "═" * 56 + "╗")
    print("║" + "STUDENT DASHBOARD".center(56) + "║")
    print("║" + f"Welcome, {username}".center(56) + "║")
    print("╠" + "═" * 56 + "╣")
    while 1:
        print("")
        print("[1] 📄 View register")
        print("[2]  ⬇  Download register")
        print("[3] 🔒 Logout")

        user_option = input(str("\n➤ Select option: "))

        if user_option == "1":
            print("")
            print("Displaying Register............")
            print("")
            username = (str(username),)
            command_handler.execute("SELECT date, username, status FROM attendance WHERE username = %s",username)
            records = command_handler.fetchall()
            for record in records:
                print(record)
        elif user_option == "2":
            print("")
            print("Downloading Register..............")
            print("")
            username = (str(username),)
            command_handler.execute("SELECT date, username, status FROM attendance WHERE username = %s",username)
            records = command_handler.fetchall()
            for record in records:
                with open("register.txt", "w") as file :
                    file.write(str(records)+"\n")
                file.close()
            print("All records have been saved ✅.")
        elif user_option == "3":
            break
        else:
            print("No valid ⚠️ option was selected ")

def auth_teacher():
    print("")
    print("─" * 50)
    print(f"👩  Teacher Login Portal".center(50))
    print("─" * 50)
    username = input(str("👤 Username : "))
    password = input(str("🔑 Password : "))
    query_vals = (username,password)
    command_handler.execute("SELECT * FROM users WHERE username= %s AND password = %s AND privilage = 'teacher'", query_vals)
    db.commit()
    if command_handler.rowcount <= 0:
        print("\n[✗] Invalid credentials")
    else:
        teacher_session()
   
def auth_admin():
    print("")
    print("─" * 50)
    print(f"🛠  Admin Login Portal".center(50))
    print("─" * 50)
    username = input(str("👤 Username : "))
    password = input(str("🔑 Password : "))
    if username == "admin":
        if password == "password":
            admin_session()
        else:
            print("INcorrect Password !! ")
    else:
        print("\n[✗] Invalid credentials")

def auth_student():
    print("")
    print("─" * 50)
    print(f"🎓  Student Login Portal".center(50))
    print("─" * 50)

    username = input(str("👤 Username : "))
    password = input(str("🔑 Password : "))
    query_vals = (username,password)
    command_handler.execute("SELECT username FROM users WHERE username= %s AND password = %s AND privilage = 'student'", query_vals)
    if command_handler.rowcount <= 0:
        print("\n[✗] Invalid credentials")
    else:
        student_session(username)




def main():
    while 1:
        print("=" * 50)
        print("WELCOME TO".center(50))
        print("CHANDIGARH UNIVERSITY".center(50))
        print("COLLEGE MANAGEMENT SYSTEM".center(50))
        print("=" * 50)


        print("1. 🎓 Login as student")
        print("2. 👩 Login as teacher")
        print("3. 🛠  Login as admin")
        print("4. ❌ EXIT")
        
        user_option = input(str("\n➤ Select option: "))

        if user_option == "1":
            auth_student()
        elif user_option == "2":
            auth_teacher()
        elif user_option == "3":
            auth_admin()
        elif user_option == "4":
            print("\nThank you for using the system.")
            break
        
        else :
            print("Not a valid Option")
    

main()