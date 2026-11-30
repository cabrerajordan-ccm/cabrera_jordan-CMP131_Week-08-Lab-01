#Student name:Jordan Cabrera
#Course number: cmp 131 
#Week number: week 8
#Lab number: lab 1 
#Assignment title: loop patterns 
#Date:11/9/26
print()
print("Pattern A")
for row in range(1,11):
    for column in range (row):
        print("+", end="")
    print()

print()
print("Pattern B")
for row in range (10,0,-1):
    for column in range (row):
        print("+", end="")
    print()
