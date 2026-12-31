Main.py
 import customtkinter as ctk

 from tkinter import *

 import os

 import hashlib

 import pickle

 import backend

 from datetime import date

 import matplotlib.pyplot as plt

 from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg




 PATH = os.path.dirname(__file__)

ctk.set_appearance_mode("Dark")

ctk.set_default_color_theme("green") # try: "blue", "green", "dark-blue"

Root = ctk.CTk()

 root.title("Company Accounts Management")

 root.geometry("800x500")




 frame = ctk.CTkFrame(root)

 frame.pack(fill="both", expand=True, padx=10, pady=10)

 # ---------------- LOGIN SCREEN ----------------

 def menu():

   clear_frame()




   label = ctk.CTkLabel(frame, text="Management System", font=("Roboto", 40))

   label.pack(pady=80)




   login_button = ctk.CTkButton(frame, text="Login", command=login)

   login_button.pack()

 def login():

   clear_frame()




   label = ctk.CTkLabel(frame, text="Login", font=("Roboto", 35))

   label.pack(pady=40)




   username_entry = ctk.CTkEntry(frame, placeholder_text="Username", width=250)

   username_entry.pack(pady=10)




   password_entry = ctk.CTkEntry(frame, placeholder_text="Password", show="*", width=250)

   password_entry.pack(pady=10)




   error_label = ctk.CTkLabel(frame, text="", text_color="red")

   error_label.pack()

def authenticate():

 try:

          with open(os.path.join(PATH, "auth.bin"), "rb") as f:

            data = pickle.load(f)




          hashed_password = hashlib.sha256(password_entry.get().encode()).hexdigest()




          if username_entry.get() == data["username"] and hashed_password == data["password"]:

            manager()

          else:

            error_label.configure(text="Invalid Credentials")

        except:

          error_label.configure(text="auth.bin missing")




   ctk.CTkButton(frame, text="Login", command=authenticate).pack(pady=20)

# ---------------- MANAGER PANEL ----------------




def manager():

   clear_frame()

 global left, right




   frame.grid_columnconfigure(0, weight=1)

   frame.grid_columnconfigure(1, weight=4)

   frame.grid_rowconfigure(0, weight=1)

left = ctk.CTkFrame(frame)

   left.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)

   right = ctk.CTkFrame(frame)

   right.grid(row=0, column=1, sticky="nsew", padx=5, pady=5)

 side_panel()

   home()

def side_panel():

   left.configure(fg_color="#1e1e2f") # dark navy panel




   ctk.CTkLabel(

      left,

      text="Company Manager",

      font=("Segoe UI", 22, "bold"),

      text_color="#00FFCC"

   ).pack(pady=30)




   button_style = {

      "width": 180,

      "height": 40,

      "corner_radius": 12,

      "font": ("Segoe UI", 14, "bold")

   }ctk.CTkButton(left, text="� Home", command=home, **button_style).pack(pady=8)

   ctk.CTkButton(left, text="� Creditors", command=company, **button_style).pack(pady=8)

   ctk.CTkButton(left, text="� Customers", command=customer, **button_style).pack(pady=8)

   ctk.CTkButton(left, text="� Records", command=view_records, **button_style).pack(pady=8)

   ctk.CTkButton(left, text="� Reports", command=reports, **button_style).pack(pady=8)

  ctk.CTkButton(

      left,

      text="� Logout",

      command=menu,

      fg_color="#ff4d4d",

      hover_color="#cc0000",

      **button_style

   ).pack(pady=25)

# ---------------- HOME ----------------

def home():

   clear_right()




   right.configure(fg_color="#2b2b3c")

profit = backend.get_profit()

   status = "Profit" if profit >= 0 else "Loss"

   color = "#00FF7F" if profit >= 0 else "#FF4C4C"




   ctk.CTkLabel(

      right,

      text="� Dashboard Overview",

      font=("Segoe UI", 28, "bold"),

      text_color="#00FFCC"

   ).pack(pady=30)

 card = ctk.CTkFrame(right, corner_radius=20, fg_color="#3a3a55")

   card.pack(pady=20, padx=40, fill="x")

   ctk.CTkLabel(

      card,

      text=f"{status}: ₹{profit:.2f}",

      font=("Segoe UI", 30, "bold"),

      text_color=color

   ).pack(pady=40)

# ---------------- COMPANY ----------------

def company():

   clear_right()

 ctk.CTkLabel(right, text="Company Payment", font=("Roboto", 25)).pack(pady=20)




   company_entry = ctk.CTkEntry(right, placeholder_text="Company Name")

   company_entry.pack(pady=5)




   product_entry = ctk.CTkEntry(right, placeholder_text="Product Name")

   product_entry.pack(pady=5)




   amount_entry = ctk.CTkEntry(right, placeholder_text="Amount")

   amount_entry.pack(pady=5)




   price_entry = ctk.CTkEntry(right, placeholder_text="Total Price")

   price_entry.pack(pady=5)




   message = ctk.CTkLabel(right, text="")

   message.pack()

   def submit():

      try:

         backend.insert_purchase(

             company_entry.get(),

             product_entry.get(),

             float(amount_entry.get()),

             float(price_entry.get()),

             str(date.today())

         )

         message.configure(text="Entry Added ✔", text_color="green")

      except:

         message.configure(text="Invalid Input", text_color="red")




   ctk.CTkButton(right, text="Submit", command=submit).pack(pady=15)

# ---------------- CUSTOMER ----------------




 def customer():

   clear_right()

   right.configure(fg_color="#2b2b3c")




   ctk.CTkLabel(right, text="Customer Transaction", font=("Roboto", 25)).pack(pady=20)




   number_entry = ctk.CTkEntry(right, placeholder_text="Phone Number", width=250,
 corner_radius=10)

   number_entry.pack(pady=5)

  price_entry = ctk.CTkEntry(right, placeholder_text="Phone Number", width=250,
corner_radius=10)

  price_entry.pack(pady=5)




  message = ctk.CTkLabel(right, text="")

  message.pack(pady=10)




  def submit():

     try:

        backend.insert_customer(

            number_entry.get(),

            float(price_entry.get()),

            str(date.today())

        )

        message.configure(text="Entry Added ✔", text_color="green")

     except Exception as e:

        message.configure(text=str(e), text_color="red")

        print(e)




  ctk.CTkButton(right, text="Submit", command=submit).pack(pady=20)




def view_records():

  clear_right()




  ctk.CTkLabel(right, text="Customer Records", font=("Roboto", 25)).pack(pady=20)

  listbox = Listbox(right, width=70, height=15)

  listbox.pack(pady=10)




  # load customer data

  try:

     data = backend.get_data("customer.csv")

     for index, row in data.iterrows():

         listbox.insert("end", f"{int(index)} | {row['number']} | {row['price']} | {row['date']}")

  except:

     pass




  # DELETE FUNCTION

  def delete_selected():

     selected = listbox.curselection()

     if not selected:

         return




     record_text = listbox.get(selected[0])

     index = int(record_text.split("|")[0].strip())




     backend.delete_customer(index)

     view_records()

# EDIT FUNCTION

  def edit_selected():

     selected = listbox.curselection()

if not selected:

      return




   record_text = listbox.get(selected[0])

   index = int(record_text.split("|")[0].strip())




   edit_window = ctk.CTkToplevel(root)

   edit_window.title("Edit Record")

   edit_window.geometry("300x200")




   ctk.CTkLabel(edit_window, text="Phone Number").pack(pady=5)

   number_entry = ctk.CTkEntry(edit_window)

   number_entry.pack(pady=5)




   ctk.CTkLabel(edit_window, text="Bill Amount").pack(pady=5)

   price_entry = ctk.CTkEntry(edit_window)

   price_entry.pack(pady=5)




   def save_changes():

      backend.update_customer(

        index,

        number_entry.get(),

        price_entry.get()

      )edit_window.destroy()

      view_records()

      ctk.CTkButton(edit_window, text="Save", command=save_changes).pack(pady=10)




   # BUTTONS

   ctk.CTkButton(right, text="Edit Selected", command=edit_selected).pack(pady=5)

   ctk.CTkButton(right, text="Delete Selected", command=delete_selected).pack(pady=5)

 def reports():

   clear_right()

# Title

   ctk.CTkLabel(right, text="Business Reports", font=("Segoe UI", 28, "bold")).pack(pady=20)




   # -------- Calculate totals --------

   total_income = 0

   try:

      data = backend.get_data("customer.csv")

      total_income = data["price"].astype(float).sum()

   except:

      pass




   total_expense = 0

   try:

      for file in backend.get_files():

          df = backend.get_data(file, true_path=True)

          total_expense += df["price"].astype(float).sum()

   except:

      pass

 profit = total_income - total_expense




 # -------- Display numbers --------

 ctk.CTkLabel(right, text=f"Total Income: ₹{total_income:.2f}", font=("Segoe UI", 18)).pack()

 ctk.CTkLabel(right, text=f"Total Expense: ₹{total_expense:.2f}", font=("Segoe UI", 18)).pack()

status = "Profit" if profit >= 0 else "Loss"

 color = "green" if profit >= 0 else "red"




 ctk.CTkLabel(

    right,

    text=f"{status}: ₹{profit:.2f}",

    font=("Segoe UI", 22, "bold"),

    text_color=color

 ).pack(pady=10)




 # -------- Chart --------

 fig = plt.Figure(figsize=(6,4), dpi=100)

 ax = fig.add_subplot(111)




 categories = ["Income", "Expense"]

 values = [total_income, total_expense]




 ax.bar(categories, values)

 ax.set_title("Income vs Expense")

 ax.set_ylabel("Amount")

   canvas = FigureCanvasTkAgg(fig, master=right)

   canvas.draw()

   canvas.get_tk_widget().pack(pady=20)        # -------- Calculate totals --------

   total_income = 0

   try:

      data = backend.get_data("customer.csv")

      total_income = data["price"].astype(float).sum()

   except:

      pass

total_expense = 0

   try:

      for file in backend.get_files():

          df = backend.get_data(file, true_path=True)

          total_expense += df["price"].astype(float).sum()

   except:

      pass




   profit = total_income - total_expense

# -------- Display numbers --------

   ctk.CTkLabel(right, text=f"Total Income: ₹{total_income:.2f}", font=("Roboto", 18)).pack()

   ctk.CTkLabel(right, text=f"Total Expense: ₹{total_expense:.2f}", font=("Roboto", 18)).pack()




   status = "Profit" if profit >= 0 else "Loss"

   color = "green" if profit >= 0 else "red"

 ctk.CTkLabel(

      right,

      text=f"{status}: ₹{profit:.2f}",

      font=("Roboto", 22),

      text_color=color

   ).pack(pady=10)

# ---------------- HELPERS ----------------




 def clear_frame():

   for widget in frame.winfo_children():

      widget.destroy()




 def clear_right():

   for widget in right.winfo_children():

      widget.destroy()

 # ---------------- START ----------------
