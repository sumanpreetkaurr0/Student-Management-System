import pymysql
import tkinter as tk 
from tkinter import messagebox
from tkinter import ttk

try:
    conn = pymysql.connect(
        host='127.0.0.1',
        user='root',
        password='hello1144',
        port=3306,
        database='Student_database'
    )
    cursor = conn.cursor()
except Exception as e:
    print(f"Error connecting to database: {e}")



# root =tk.Tk()
# root.title("Student System") 
# root.geometry("800x500")   

# sidebar = tk.Frame(root, bg="#2c3e50", width=150)
# sidebar.pack(side="left", fill="y")

# main_area =tk.Frame(root, bg="#ecf0f1")
# main_area.pack(side="right", expand=True, fill="both")



def add_student(name_entry, age_entry, course_entry):
    name = name_entry.get()
    age = age_entry.get()
    course = course_entry.get()

    if name == "" or age == "" or course == "":
        messagebox.showerror("Error", "All fields required")
        return

    query = "INSERT INTO students (name, age, course) VALUES (%s, %s, %s)"
    cursor.execute(query, (name, age, course))
    conn.commit()
    messagebox.showinfo("Success", "Student Added")

def view_students(table):
    table.delete(*table.get_children())
    cursor.execute("SELECT * FROM students")
    data = cursor.fetchall()
    for row in data:
        table.insert("", "end" , values=row)

def delete_student(id_entry):
    try:
        student_id = id_entry.get()
        if student_id == "":
            messagebox.showerror("Error", "Enter ID first")
            return

        query = "DELETE FROM students WHERE id=%s"
        cursor.execute(query, (int(student_id),))
        conn.commit()

        if cursor.rowcount > 0:
            messagebox.showinfo("Success", "Deleted successfully")
        else:
            messagebox.showerror("Error", "ID not found")
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid numeric ID")

def search_student(name_entry, table):
    name = name_entry.get()
    if name == "":
        messagebox.showerror("Error","Enter name to search")
        return
    
    table.delete(*table.get_children())
    query = "SELECT * FROM students WHERE name = %s"
    cursor.execute(query, (name,))      
    data = cursor.fetchall()
    if data:
        for row in data:
            table.insert("", "end", values=row)
    else:
        messagebox.showinfo("Not Found", "No student found with that name")


def main_app():
    root = tk.Tk()
    root.title("Student Management System")
    root.geometry("600x700")
    root.configure(bg="#f2f2f2")
    sidebar = tk.Frame(root, bg="#2c3e50", width=150)
    sidebar.pack(side="left", fill="y")
    main_area =tk.Frame(root, bg="#ecf0f1")
    main_area.pack(side="right", expand=True, fill="both")

    title = tk.Label(root, text="STUDENT MANAGEMENT SYSTEM", font=("Arial", 18, "bold"), bg="#f2f2f2", fg="#333")
    title.pack(pady=10)

    frame = tk.Frame(root, bg="white", padx=10, pady=10)
    frame.pack(pady=10)

    form = tk.Frame(main_area , bg="#ecf0f1")
    form.pack(pady=20)

    
    tk.Label(frame, text="Name", bg="white").grid(row=0, column=0, padx=5, pady=5)
    name_entry = tk.Entry(frame, width=30)
    name_entry.grid(row=0, column=1)

    tk.Label(frame, text="Age", bg="white").grid(row=1, column=0, padx=5, pady=5)
    age_entry = tk.Entry(frame, width=30)
    age_entry.grid(row=1, column=1)

    tk.Label(frame, text="Course", bg="white").grid(row=2, column=0, padx=5, pady=5)
    course_entry = tk.Entry(frame, width=30)
    course_entry.grid(row=2, column=1)

    tk.Label(frame, text="ID (for Del/Upd)", bg="white").grid(row=3, column=0, padx=5, pady=5)
    id_entry = tk.Entry(frame, width=30)
    id_entry.grid(row=3, column=1)

    # btn_frame = tk.Frame(root, bg="#f2f2f2")
    # btn_frame.pack(pady=10)

    tk.Button(sidebar, text="Add Student", command=add_student, width=10, bg="#75C277", fg="white",).pack(pady=10)
    tk.Button(sidebar, text="View", command=view_students, width=10, bg="#4F7EC5", fg="white",).pack(pady=10)
    tk.Button(sidebar, text="Search",command=search_student, width=10, bg="#D8EA64", fg="black",).pack(pady=10)
    tk.Button(sidebar, text="Delete",command=delete_student, width=10, bg="#DE8EC1", fg="white",).pack(pady=10)

   
    table = ttk.Treeview(root, columns=("ID", "Name", "Age", "Course"), show="headings")
    table.heading("ID", text="ID")
    table.heading("Name", text="Name")
    table.heading("Age", text="Age")
    table.heading("Course", text="Course")
    table.column("ID", width=50)
    table.pack(pady=20, fill="both", expand=True)

    root.mainloop()



def check_login():
    username = user_entry.get()
    password = pass_entry.get()

    if username == "HeyAdmin" and password == "1144":
        login_window.destroy()  # Close login
        main_app()             # Open main system
    else:
        messagebox.showerror("Error", "Invalid Login Details")

login_window = tk.Tk()
login_window.title("Login Page")
login_window.geometry("300x250")

tk.Label(login_window, text="ADMIN LOGIN", font=("Arial", 12, "bold")).pack(pady=10)
tk.Label(login_window, text="Username").pack()
user_entry = tk.Entry(login_window)
user_entry.pack(pady=5)

tk.Label(login_window, text="Password").pack()
pass_entry = tk.Entry(login_window, show="*")
pass_entry.pack(pady=5)

tk.Button(login_window, text="Login", width=15, bg="#333", fg="white", command=check_login).pack(pady=20)

login_window.mainloop()
