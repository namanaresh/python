count=0

while count<5:
    print (count)
    count = count+1

c = range(1,10)
for i in c:
    print(i)

#   finding given number is even or odd
number = int(input("enter a number"))
if number % 2==0:
    print ("even dude")
else:
    print("try another number dude")

for i in range(1,10):
    if i==5:
        break
    print(i)

for i in range(10):
    if i%2 == 0:
        continue
    print(i)

for i in range (1,10,2):
    print(i)

sum=0
count=1
n=10
while count<=n:
    count = count+1
    sum = sum+count
print (sum)   

sum=0
count=0
n=10
while count<=n:
    sum = sum+count
    count = count+1    
print (sum)  

count = 0
sum =0
for i in range (1,11):
    sum =sum+i
print(sum)
#Print inside the loop → shows progress at each step.

#Print outside the loop → shows only the final result.

#print the prime numbers from 1 to 100
for i in range (2,11):
    for num in range (2,i):
        if i % num == 0:
        print(i)