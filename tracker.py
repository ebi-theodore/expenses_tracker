from datetime import datetime as ds
import tabulate as tt
import pandas as pd
import csv
import uuid as ud
import matplotlib.pyplot as plt



def read_file():
    try:
        with open("expenses.csv", "r") as csvfile:
            csvreader = csv.reader(csvfile)
            field = next(csvreader)
            results = [row for row in csvreader ]
            
            print(tt.tabulate(
                results,
                headers=field,
                tablefmt="fancy_grid",
                numalign="center"
            ))
    except FileNotFoundError:
        print("File not found. Please make sure 'expenses.csv' exists.")

def write_fun(name:str,description:str,amount:float,categorial:str):
    try:
        with open("expenses.csv","a",newline="\n") as csvfile:
            writer = csv.writer(csvfile)
            id_gent = genertion_id()
            dat = ds.now().strftime("%d/%m/%Y")
            writer.writerow([id_gent,name,description,float(amount),categorial,dat])

    except FileExistsError:
        raise "FILE EXists error"
    except TypeError:
        raise "you type wrong"


def filter_by_name(target_name:str):
    try:
        with open("expenses.csv",'r') as f:
           read = csv.DictReader(f)
           fount = False
           for row in read:
               if row["name"] == target_name:
                   print("name :",row["name"])
                   print("description :",row["description"])
                   print("amount :",row["amount"])
                   print("category :",row["categorial"])
                   print("date :",row["date"])
                   found = True
            
    except ValueError:
        raise "Value not found"

def create_pie_plot():
    df = pd.read_csv("expenses.csv")   
    fig = plt.pie(df["amount"],labels=df["categorial"],autopct="%1.1f%%")
    plt.show()


def genertion_id():
    id_gen = ud.uuid1()
    return id_gen
   


