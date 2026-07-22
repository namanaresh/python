#  determine the year is leap or not .!

year = int(input("enter the year"))
if year % 4 ==0:
    print("entered year is a leap year")
else:
    print ("entered year is not a leap year")    

## creating  calculator using nested statements

num1 = int(input("enter a first number"))
num2 = int(input("enter a second number"))
operation = input ("enter (+, - ,/ ,*): ")

if operation == '+':
   result = num1 + num2
elif  operation == '-':
   result = num1 - num2
elif  operation == '*':
   result = num1 * num2
elif  operation == '/':
   result = num1 / num2
else:
   print ("please select (+, - ,/ ,*)")
print("Result:", result)

## determine the ticket price based on age 
try:
    age = int(input("please neter your age : "))

    if age < 18:
        print ("please pay 100 rs")
    elif age <= 40:
        print ("please pay 150 rs") 
    elif age >= 40:
        print ("please pay 200 rs")   
except:
    print("invalid user input")         
