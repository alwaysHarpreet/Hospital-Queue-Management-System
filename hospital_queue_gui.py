import tkinter as tk
from tkinter import messagebox
from collections import deque


class Patient:
    def __init__(self, token, name, priority):
        self.token = token
        self.name = name
        self.priority = priority  


normal_queue = deque()
emergency_queue = deque()

token_counter = 1
consulted_count = 0
CONSULT_TIME = 5 * 60  



def register_patient():
    global token_counter

    name = name_entry.get().strip()
    is_emergency = emergency_var.get()

    if not name:
        messagebox.showwarning("Input Error", "Please enter patient name")
        return

    patient = Patient(token_counter, name, 1 if is_emergency else 2)
    token_counter += 1

    if is_emergency:
        emergency_queue.append(patient)
        status_label.config(
            text=f"Emergency patient registered • Token {patient.token}",
            fg="#c0392b"
        )
    else:
        normal_queue.append(patient)
        status_label.config(
            text=f"Patient registered • Token {patient.token}",
            fg="#2c3e50"
        )

    name_entry.delete(0, tk.END)
    emergency_var.set(False)


def get_next_patient():
    if emergency_queue:
        return emergency_queue[0]
    if normal_queue:
        return normal_queue[0]
    return None


def consult_patient():
    global consulted_count

    current = get_next_patient()
    if not current:
        messagebox.showinfo("Info", "No patients waiting")
        return

    current_label.config(
        text=f"🧑 Current: {current.name} (Token {current.token})"
    )

    if emergency_queue:
        emergency_queue.popleft()
    else:
        normal_queue.popleft()

    consulted_count += 1

    next_p = get_next_patient()
    if next_p:
        next_label.config(
            text=f"➡ Next: {next_p.name} (Token {next_p.token})"
        )
    else:
        next_label.config(text="➡ Next: None")


def show_all_patients():
    win = tk.Toplevel(root)
    win.title("Waiting Patients")
    win.geometry("380x320")
    win.configure(bg="white")

    tk.Label(
        win, text="Waiting Patients",
        font=("Segoe UI", 14, "bold"),
        bg="white"
    ).pack(pady=10)

    text = tk.Text(win, width=42, height=14, font=("Consolas", 10))
    text.pack(padx=10, pady=5)

    if not emergency_queue and not normal_queue:
        text.insert(tk.END, "No patients waiting.")
    else:
        text.insert(tk.END, "🚨 Emergency Patients\n")
        for p in emergency_queue:
            text.insert(tk.END, f"  Token {p.token} • {p.name}\n")

        text.insert(tk.END, "\n👥 Normal Patients\n")
        for p in normal_queue:
            text.insert(tk.END, f"  Token {p.token} • {p.name}\n")

    text.config(state=tk.DISABLED)


def show_average_waiting_time():
    waiting = len(emergency_queue) + len(normal_queue)

    if consulted_count == 0 or waiting == 0:
        messagebox.showinfo("Average Waiting Time", "0 minutes")
        return

    total_time = waiting * CONSULT_TIME
    avg_seconds = total_time // consulted_count

    minutes = avg_seconds // 60
    seconds = avg_seconds % 60

    messagebox.showinfo(
        "Average Waiting Time",
        f"{minutes} minutes {seconds} seconds"
    )



root = tk.Tk()
root.title("Hospital Queue Management System")
root.geometry("520x560")
root.configure(bg="#ecf2f9")
root.resizable(False, False)


tk.Label(
    root,
    text="Hospital Queue Management System",
    font=("Segoe UI", 18, "bold"),
    bg="#ecf2f9",
    fg="#2c3e50"
).pack(pady=15)


card = tk.Frame(root, bg="white", bd=0)
card.pack(padx=20, pady=10, fill="x")

tk.Label(card, text="Patient Name", bg="white",
         font=("Segoe UI", 10)).pack(pady=(15, 2))

name_entry = tk.Entry(card, font=("Segoe UI", 11), width=30)
name_entry.pack(pady=5)

emergency_var = tk.BooleanVar()
tk.Checkbutton(
    card,
    text="Emergency Case",
    variable=emergency_var,
    bg="white",
    font=("Segoe UI", 10),
    fg="#c0392b"
).pack(pady=5)

def styled_button(text, command):
    return tk.Button(
        card,
        text=text,
        command=command,
        width=30,
        font=("Segoe UI", 10, "bold"),
        bg="#3498db",
        fg="white",
        activebackground="#2980b9",
        bd=0,
        pady=6
    )

styled_button("Register Patient", register_patient).pack(pady=6)
styled_button("Consult Next Patient", consult_patient).pack(pady=6)
styled_button("Show All Waiting Patients", show_all_patients).pack(pady=6)
styled_button("Show Average Waiting Time", show_average_waiting_time).pack(pady=6)


current_label = tk.Label(
    root,
    text="🧑 Current: None",
    font=("Segoe UI", 11),
    bg="#ecf2f9"
)
current_label.pack(pady=10)

next_label = tk.Label(
    root,
    text="➡ Next: None",
    font=("Segoe UI", 11),
    bg="#ecf2f9"
)
next_label.pack(pady=2)

status_label = tk.Label(
    root,
    text="",
    font=("Segoe UI", 10),
    bg="#ecf2f9"
)
status_label.pack(pady=10)

root.mainloop()
