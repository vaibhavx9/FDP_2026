FILE_NAME = "finance_tracker.txt"

print("Enter 1 for income")
print("Enter 2 for expense")
print("Enter 3 for summary")
print("Enter 4 for exit")

def addentry(entry_type, amount):
    if amount <= 0:
        print("Invalid amount.")
        return {}
    with open(FILE_NAME, "a") as file:
        file.write(f"{entry_type},{amount}\n")
    return f"{entry_type},{amount}"

def balance():
    pass

income=0
expense=0
with open(FILE_NAME,"r") as file:
    for line in file:
        entry_type,amount = line.strip().split(",")
        amount = float (amount)
        if entry_type == "Income":
            income += amount

while True:
    o= int(input("Enter operation: "))
    if o==1:
        i=float(input("Enter income amount: "))
        income += i
    elif o==2:
        e=float(input("Enter expense amount: "))
        expense += e
    elif o==3:
        balance = income - expense
        print("your balance is:",balance)
    elif o==4:
        print("Exiting the program.")
        break
    else:
        print("Invalid operation selected.")