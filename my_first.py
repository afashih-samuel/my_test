import tkinter as tk
from tkinter import messagebox

import mysql.connector

def insert_contact():
    name = entry_name.get()
    phone = entry_phone.get()
    if not name or not phone:
        messagebox.showwarning("Input Error", "Please fill in all fields.")
        return
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="samuel",
            password="",
            database="my_db"
        )
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO contacts (name, telephone_number) VALUES (%s, %s)",
            (name, phone)
        )
        conn.commit()
        cursor.close()
        conn.close()
        messagebox.showinfo("Success", "Contact inserted successfully!")
        entry_name.delete(0, tk.END)
        entry_phone.delete(0, tk.END)
    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", f"Error: {err}")

def display_contacts():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="samuel",
            password="",
            database="my_db"
        )
        cursor = conn.cursor()
        cursor.execute("SELECT name, telephone_number FROM contacts")
        contacts = cursor.fetchall()
        cursor.close()
        conn.close()
        display_window = tk.Toplevel(root)
        display_window.title("All Contacts")
        text = tk.Text(display_window, width=40, height=15)
        text.pack(padx=10, pady=10)
        if contacts:
            for name, phone in contacts:
                text.insert(tk.END, f"Name: {name}, Phone: {phone}\n")
        else:
            text.insert(tk.END, "No contacts found.\n")
        text.config(state=tk.DISABLED)
    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", f"Error: {err}")

root = tk.Tk()
root.title("Add Contact")

tk.Label(root, text="Name:").grid(row=0, column=0, padx=10, pady=5)
entry_name = tk.Entry(root)
entry_name.grid(row=0, column=1, padx=10, pady=5)

tk.Label(root, text="Telephone Number:").grid(row=1, column=0, padx=10, pady=5)
entry_phone = tk.Entry(root)
entry_phone.grid(row=1, column=1, padx=10, pady=5)
tk.Button(root, text="Insert", command=insert_contact).grid(row=2, column=0, columnspan=2, pady=10)

# Buttons for Insert and Display
button_frame = tk.Frame(root)
button_frame.grid(row=2, column=0, columnspan=2, pady=10)
tk.Button(button_frame, text="Insert", command=insert_contact, width=10).pack(side=tk.LEFT, padx=5)
tk.Button(button_frame, text="Display", command=display_contacts, width=10).pack(side=tk.LEFT, padx=5)

root.mainloop()