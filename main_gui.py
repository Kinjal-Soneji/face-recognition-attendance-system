import tkinter as tk
from tkinter import messagebox
import subprocess
import os
import sys

def run_script(script_name, success_message):
    try:
        # Using sys.executable ensures we use the exact same Python interpreter 
        # running this GUI script to execute the component scripts.
        subprocess.run([sys.executable, script_name], check=True)
        status_label.config(text=success_message, fg="green")
    except subprocess.CalledProcessError:
        status_label.config(text=f"Error running {script_name}", fg="red")
    except FileNotFoundError:
        status_label.config(text=f"{script_name} not found", fg="red")

def capture_images():
    enrollment = enrollment_var.get()
    name = name_var.get()
    if not enrollment or not name:
        messagebox.showwarning("Input Error", "Please enter both Enrollment Number and Student Name.")
        return
        
    status_label.config(text="Capturing images... Please look at the camera.", fg="blue")
    root.update()
    
    try:
        subprocess.run([sys.executable, 'takeImage.py', enrollment, name], check=True)
        status_label.config(text="Images Captured Successfully", fg="green")
        messagebox.showinfo("Success", f"Capture and details saved for {name}")
    except subprocess.CalledProcessError:
        status_label.config(text="Error running takeImage.py", fg="red")
    except FileNotFoundError:
        status_label.config(text="takeImage.py not found", fg="red")

def train_model():
    status_label.config(text="Training model... Please wait.", fg="blue")
    root.update()
    run_script('trainImage.py', "Training Completed")

def mark_attendance():
    enrollment = enrollment_var.get()
    name = name_var.get()
    if not enrollment or not name:
        messagebox.showwarning("Input Error", "Please enter both Enrollment Number and Student Name.")
        return
        
    status_label.config(text="Marking attendance... Please look at the camera.", fg="blue")
    root.update()
    
    try:
        script_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'automaticAttendance.py')
        result = subprocess.run(["python", script_path, enrollment, name], check=True, capture_output=True, text=True)
        status_label.config(text="Attendance Marked", fg="green")
        messagebox.showinfo("Success", f"Attendance marked for {name}")
    except subprocess.CalledProcessError as e:
        error_msg = e.stderr if e.stderr else str(e)
        status_label.config(text="Error running automaticAttendance.py", fg="red")
        messagebox.showerror("Execution Error", f"Script failed with error:\n{error_msg}")
    except FileNotFoundError:
        status_label.config(text="automaticAttendance.py not found", fg="red")
        messagebox.showerror("File Error", "Could not find automaticAttendance.py in the same directory.")
    except Exception as e:
        status_label.config(text="An unexpected error occurred", fg="red")
        messagebox.showerror("Error", f"Unexpected error: {str(e)}")

def view_attendance():
    if os.path.exists('Attendance.csv'):
        # Opens the CSV file using the default system application (e.g., Excel or Notepad)
        try:
            os.startfile('Attendance.csv')
            status_label.config(text="Opened Attendance.csv", fg="green")
            messagebox.showinfo("Success", "Attendance file opened in your default viewer.")
        except Exception as e:
            messagebox.showinfo("View Attendance", "Please open Attendance.csv in the project folder to view the records.")
            status_label.config(text="Attendance file ready to view", fg="green")
    else:
        messagebox.showwarning("File Not Found", "Attendance.csv does not exist yet. Please mark attendance first.")

# Setup Main Window
root = tk.Tk()
root.title("Face Recognition Attendance System")
root.geometry("600x400")
root.configure(bg="#f0f4f8")

# Clear previous data from Attendance.csv when system starts
attendance_file = 'Attendance.csv'
try:
    with open(attendance_file, 'w', encoding='utf-8') as f:
        f.write("Name,Enrollment,Time\n")
except Exception:
    pass

# Styling Definitions
title_font = ("Helvetica", 20, "bold")
button_font = ("Helvetica", 14)
bg_color = "#f0f4f8"
btn_color = "#4a90e2"
text_color = "#333333"

# UI Layout
title_label = tk.Label(root, text="Attendance Management System", font=title_font, bg=bg_color, fg=text_color)
title_label.pack(pady=15)

# Input Variables
enrollment_var = tk.StringVar()
name_var = tk.StringVar()

# Input Frame
input_frame = tk.Frame(root, bg=bg_color)
input_frame.pack(pady=10)

tk.Label(input_frame, text="Enrollment No:", font=("Helvetica", 12), bg=bg_color, fg=text_color).grid(row=0, column=0, padx=10, pady=5, sticky="e")
entry_enrollment = tk.Entry(input_frame, textvariable=enrollment_var, font=("Helvetica", 12))
entry_enrollment.grid(row=0, column=1, padx=10, pady=5)

tk.Label(input_frame, text="Student Name:", font=("Helvetica", 12), bg=bg_color, fg=text_color).grid(row=1, column=0, padx=10, pady=5, sticky="e")
entry_name = tk.Entry(input_frame, textvariable=name_var, font=("Helvetica", 12))
entry_name.grid(row=1, column=1, padx=10, pady=5)

btn_frame = tk.Frame(root, bg=bg_color)
btn_frame.pack(pady=10)

# Row 1
btn_capture = tk.Button(btn_frame, text="1. Capture Images", font=button_font, bg=btn_color, fg="white", width=20, relief="flat", command=capture_images)
btn_capture.grid(row=0, column=0, pady=10, padx=10)

btn_train = tk.Button(btn_frame, text="2. Train Model", font=button_font, bg=btn_color, fg="white", width=20, relief="flat", command=train_model)
btn_train.grid(row=0, column=1, pady=10, padx=10)

# Row 2
btn_mark = tk.Button(btn_frame, text="3. Mark Attendance", font=button_font, bg=btn_color, fg="white", width=20, relief="flat", command=mark_attendance)
btn_mark.grid(row=1, column=0, pady=10, padx=10)

btn_view = tk.Button(btn_frame, text="4. View Attendance", font=button_font, bg=btn_color, fg="white", width=20, relief="flat", command=view_attendance)
btn_view.grid(row=1, column=1, pady=10, padx=10)

# Status output label
status_label = tk.Label(root, text="Welcome! Please select an option.", font=("Helvetica", 12), bg=bg_color, fg="#555555")
status_label.pack(pady=30)

root.mainloop()
