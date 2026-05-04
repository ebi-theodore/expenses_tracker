from tracker import (read_file,write_fun,filter_by_name,create_pie_plot)


def main():
    print(""" 
1. type read for view expenses
2. type write for create expenses
3. type summary for pie chart
4. type search for filter by name""")
    
    ask_opertion_input = input("what you want to use write,summary,search:")
    if ask_opertion_input == None:
        exit()

    if ask_opertion_input == "read":
        read_file()

    elif ask_opertion_input == "write":
        expenses_name = input("give a name for your expenses :")
        description = input("give a description for your expenses :")
        amount = float(input("give a amount for your expenses :"))
        categorial = input("give a give a categorial for your expenses : ")
        write_fun(expenses_name,description,amount,categorial)
        print("successfuly create expenses")
    
    elif ask_opertion_input == "summary":
        create_pie_plot()

    elif ask_opertion_input == "search":
        ask_filter_name = input("type the name:")
        filter_by_name(ask_filter_name)

def start_fun():
    while True:
        ask_user_continou = input("you want run this app or not (y/n):")
        if ask_user_continou == "y":
            main()
        elif ask_user_continou == "n":
            print("Exiting...")
            break

if __name__ == "__main__":
    start_fun()