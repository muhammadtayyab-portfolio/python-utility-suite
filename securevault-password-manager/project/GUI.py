from pass_gen import generate_password, check_pass
from records import records,read_all,search
from tkinter import ttk,Tk,messagebox
import tkinter as tk
from pathlib import Path



# ---------------------------- PASSWORD GENERATOR ------------------------------- #

def generate_password1():
    password = generate_password()
    pass_entry.delete(0, tk.END)
    pass_entry.insert(0,password)


def check_password1():
    password = pass_entry.get()
    email = email_entry.get()
    web = web_entry.get()
    try:
        check_pass(password,email)
        records(web=web, email=email, password=password)
        messagebox.showinfo("Success","Password saved successfully")
    except Exception as e:
        messagebox.showwarning("Warning",e)
    
    # ---------------------------- SAVE PASSWORD ------------------------------- #
    

def Tree_view(data):
    for row in show_data.get_children():
        show_data.delete(row)

    for row in data:
        show_data.insert("", "end", values=row)

def Show_all():
    data = read_all()
    Tree_view(data=data)
    
def Search():
    key = search_entry.get()
    try:
        data = search(key)
        Tree_view(data)
    except Exception as e:
        messagebox.showwarning("Warning", e)




# ---------------------------- UI SETUP ------------------------------- #


def main(root):
    global web_entry, email_entry, pass_entry, search_entry, show_data
    window = root
    window.title("Password Manager")
    window.config(padx=50,pady=50)

    img_path = Path(__file__).parent/"logo.png"
    img = tk.PhotoImage(file=str(img_path),height=200,width=200)
    canvas = tk.Canvas(width=200,height=200)
    canvas.create_image(100,100, image = img)
    canvas.image = img
    canvas.grid(row=0,column=1)

    web_lable = ttk.Label(window, text="Website:  ")
    web_lable.grid(row=1,column=0)
    web_entry = ttk.Entry(width=35)
    web_entry.focus()
    web_entry.grid(row=1,column=1, columnspan=2,sticky="W")

    email_lable = ttk.Label(window, text="Email/Username:  ")
    email_lable.grid(row=2,column=0)
    email_entry = ttk.Entry(width=35)
    email_entry.insert(0,"example@gmail.com")
    email_entry.grid(row=2,column=1, columnspan=2,sticky="W")

    pass_lable = ttk.Label(window, text="Password:")
    pass_lable.grid(row=3, column=0)

    pass_entry = ttk.Entry(window, width=35)
    pass_entry.grid(row=3, column=1, sticky="W")

    generate_btn = ttk.Button(window, text="Generate Password",command=generate_password1)
    generate_btn.grid(row=3, column=2, sticky="W",)

    add_btn = ttk.Button(window, text="Add",width=35,command=check_password1)
    add_btn.grid(row=4, column=1,columnspan=2,sticky="W")

    Show_all_btn = ttk.Button(window, text="Show All",width=10,command=Show_all)
    Show_all_btn.grid(row=5, column=0,columnspan=2,sticky="W",pady=50)
    search_entry = ttk.Entry(window, width=21)
    search_entry.grid(row=5, column=1, sticky="E")
    Search_btn = ttk.Button(window, text="Search",width=10,command=Search)
    Search_btn.grid(row=5, column=2,columnspan=2,sticky="W",pady=50)


    show_data = ttk.Treeview(window)
    show_data['columns'] = ("Website","Email","Password")
    show_data.column("#0",width=0,stretch=False)
    show_data.column("Website",width=150)
    show_data.column("Email",width=200)
    show_data.column("Password",width=120)
    show_data.heading("Website",text="Website")
    show_data.heading("Email",text="Email")
    show_data.heading("Password",text="Password")
    show_data.grid(row=6, column=0, columnspan=3,pady=10)

