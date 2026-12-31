menu()

 root.mainloop()

BACKEND.PY

import pandas as pd

import os

import shutil

PATH = os.path.dirname(__file__)

def get_data(file, true_path=False):

  if true_path:

    file_path = file

  else:

    file_path = os.path.join(PATH, file)

if not os.path.exists(file_path):

    return pd.DataFrame(columns=["date", "product",

"amount", "price"])

return pd.read_csv(file_path, index_col=0)

def insert_purchase(company, product, amount, price,

date):

  file_path = os.path.join(PATH, f"company

data/{company}.csv")

  if not os.path.exists(file_path):

      shutil.copy(

          os.path.join(PATH, "company

data/__template__.csv"),

          file_path

      )

data = get_data(file_path, true_path=True)

last_index = 0 if data.empty else data.index.max() + 1

data.loc[last_index] = {

      "date": date,

      "product": product,

      "amount": amount,

      "price": price

  }

data.to_csv(file_path)

def insert_customer(number, price, date):

  file_path = os.path.join(PATH, "customer.csv")

if not os.path.exists(file_path):

      df = pd.DataFrame(columns=["number", "price",

"date"])

      df.to_csv(file_path)




  data = pd.read_csv(file_path, index_col=0,

dtype={"number": str})

last_index = 0 if data.empty else data.index.max() + 1

data.loc[last_index] = {

      "number": str(number),

      "price": float(price),

      "date": date

  }

data.to_csv(file_path)

def get_files():

  directory = os.path.join(PATH, "company data")

  for filename in os.listdir(directory):

      f = os.path.join(directory, filename)

      if os.path.isfile(f) and filename != "__template__.csv":

        yield f

def get_profit():

  profit = 0




  # subtract company expenses

  for file in get_files():

    data = get_data(file, true_path=True)

    if "price" in data.columns:

       profit -= data["price"].astype(float).sum()




  # add customer income

  file_path = os.path.join(PATH, "customer.csv")

  if os.path.exists(file_path):

    data = get_data(file_path)

    if "price" in data.columns:

       profit += data["price"].astype(float).sum()

return profit

def delete_customer(index):

  file_path = os.path.join(PATH, "customer.csv")

 if not os.path.exists(file_path):

    return

 data = pd.read_csv(file_path, index_col=0)

  if index in data.index:

    data = data.drop(index)

    data.to_csv(file_path)

def update_customer(index, new_number, new_price):

  file_path = os.path.join(PATH, "customer.csv")

  if not os.path.exists(file_path):

    return

  data = pd.read_csv(file_path, index_col=0,

dtype={"number": str})




  try:

    index = int(index)

    new_price = float(new_price)

    new_number = str(new_number)




except:

  return

if index in data.index:

  data.loc[index, "number"] = new_number

  data.loc[index, "price"] = new_price

  data.to_csv(file_path)

OUTPUT


  CONCLUSION AND FUTURE SCOPE

The Company Accounts Management System

successfully provides a simple and effective way to

manage business financial transactions.

The system:

     Automates profit calculation

     Reduces manual errors

     Provides graphical insights

     Improves financial tracking

It demonstrates the practical use of Python in

developing real-world business applications.

FUTURE SCOPE

The project can be further enhanced with:

  1. MySQL database integration

  2. Multi-user login system

  3. GST billing system

  4. Invoice generation (PDF export)

5. Backup and restore feature

6. Cloud-based deployment

7. Mobile app version

8. Advanced analytics dashboard
