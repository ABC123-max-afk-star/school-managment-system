import tkinter as tk
from tkinter import messagebox
import database

database.connect()

def refresh_list():
    listbox.delete(0, tk.END)
    for row in database.view():
        listbox.insert(tk.END, row)

def add_student():
    database.insert(entry_roll.get(), entry_name.get(), entry_class.get())
    refresh_list()
    clear()

def delete_student():
    try:
        selected = listbox.get(listbox.curselection())
        database.delete(selected[0])
        refresh_list()
    except:
        messagebox.showwarning("Warning", "Select a student")

def search_student():
    listbox.delete(0, tk.END)
    for row in database.search(entry_roll.get(), entry_name.get()):
        listbox.insert(tk.END, row)

def clear():
    entry_roll.delete(0, tk.END)
    entry_name.delete(0, tk.END)
    entry_class.delete(0, tk.END)

root = tk.Tk()
root.title("School Management System")
root.geometry("700x500")

# Labels
tk.Label(root, text="Roll Number").grid(row=0, column=0)
tk.Label(root, text="Name").grid(row=1, column=0)
tk.Label(root, text="Class").grid(row=2, column=0)

# Entries
entry_roll = tk.Entry(root)
entry_roll.grid(row=0, column=1)

entry_name = tk.Entry(root)
entry_name.grid(row=1, column=1)

entry_class = tk.Entry(root)
entry_class.grid(row=2, column=1)

# Buttons
tk.Button(root, text="Add", command=add_student).grid(row=3, column=0)
tk.Button(root, text="Search", command=search_student).grid(row=3, column=1)
tk.Button(root, text="View All", command=refresh_list).grid(row=3, column=2)
tk.Button(root, text="Delete", command=delete_student).grid(row=3, column=3)

# Listbox
listbox = tk.Listbox(root, width=80)
listbox.grid(row=4, column=0, columnspan=4)

refresh_list()

root.mainloop()