##  determine the year is leap or not .!

# year = int(input("enter the year"))
# if year % 4 ==0:
#     print("entered year is a leap year")
# else:
#     print ("entered year is not a leap year")    

### creating  calculator using nested loop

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
