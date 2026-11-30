#Student name:Jordan Cabrera
#Course number: cmp 131 
#Week number: week 8
#Lab number: lab 1 
#Assignment title: sales bar
#Date:11/9/26
store_one=float(input("Enter today's sales for store 1:$"))
while store_one < 0:
    print("Error: Sales cannot be negative.")
    store_one = float(input("Enter sales for Store_one : $"))
store_two=float(input("Enter today's sales for store 2:$"))
while store_two < 0:
    print("Error: Sales cannot be negative.")
    store_two= float(input("Enter sales for Store_two : $"))
store_three=float(input("Enter today's sales for store 3:$"))
while store_three < 0:
    print("Error: Sales cannot be negative.")
    store_three= float(input("Enter sales for Store_three : $"))
store_four=float(input("Enter today's sales for store 4:$"))
while store_four < 0:
    print("Error: Sales cannot be negative.")
    store_four = float(input("Enter sales for Store_four : $"))
store_five=float(input("Enter today's sales for store 5:$"))
while store_five< 0:
    print("Error: Sales cannot be negative.")
    store_five = float(input("Enter sales for Store_five : $"))
stars1 = int(store_one / 100)
stars2 = int(store_two / 100)
stars3 = int(store_three / 100)
stars4 = int(store_four / 100)
stars5 = int(store_five / 100)
print("SALES BAR CHART")
print("Each * represents $100")
print("Store_one: ", end="")
for star in range(stars1):
    print("*", end="")
print()
print("Store_two: ", end="")
for star in range(stars2):
    print("*", end="")
print()
print("Store_three: ", end="")
for star in range(stars3):
    print("*", end="")
print()
print("Store_four: ", end="")
for star in range(stars4):
    print("*", end="")
print()
print("Store_five: ", end="")
for star in range(stars5):
    print("*", end="")
print()