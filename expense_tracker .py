income = int(input("enter your income :"))

while income < 0:
    print("income cannot be negative. try again.")
    income = int(input("enter your income :"))

expenses = []

count = int(input("how many expense do you want to add ?"))

while count < 1:
    print("please enter at least 1 expense.")
    count = int(input("how many expense do you want to add ?"))

i = 1

while i <= count:
    category = input("enetr expense category :")

    while category.strip() == "":
        print("category cannot be empty.try again.")
        category = input("enter expense category :")
    amount = int(input("enter expense amount :"))

    while amount < 0:
        print("expense cannot be negative .try again.")
        amount = int(input("enter expense amount :"))

    expense = [category , amount]
    expenses.append(expense)
   
    i = i + 1
total_expenses = 0

for expense in expenses :
    total_expenses = total_expenses + expense[1]

if expenses:
    highest_expense = expenses[0]

    for expense in expenses:
        if expense[1] > highest_expense[1]:
            highest_expense = expense

    print("highest expense :",highest_expense[0], "- Rs.", highest_expense[1])

if expenses:
    lowest_expense = expenses[0]

    for expense in expenses:
        if expense[1] < lowest_expense[1]:
            lowest_expense = expense

    print("lowest expense:", lowest_expense[0], "-Rs.", lowest_expense[1])

balance = income - total_expenses

if income > 0:
    expese_percentage = (total_expenses / income) * 100
    print("expense percentage :", expese_percentage, "%")

    if expese_percentage >= 80:
        print("warning: you have spent 80% or more of your income!")

    else:
        print("good! your spending is below 80% of your income.  ")

else:
    print("income should be greater than zero .")

print("\n=========EXPENSE DETAILS==========")

for expense in expenses :
    print(f"{expense[0].title():<15} Rs. {expense[1]:>8}")

print("\n=========FINANCIAL SUMMARY==========")

print("total income :",income)
print("total expenses :", total_expenses)
print("reamining balance :", balance) 

if balance > 0:
    print("status: you are within buget !")

elif balance == 0:
    print("status : your income is fully used.")

else:
    print("status : budget exceeded !")