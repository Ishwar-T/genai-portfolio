"""
#Print all numbers from 1 to 100 that are even.
for num in range(1,101):
    if(num % 2 == 0 ):
        print(num)

#Print all numbers from 1 to 50 that are divisible by 4 but not by 3.
for num in range(1,51):
    if(num %4 == 0 and num % 3 != 0):
        print(num)

#Ask the user for a number and print if it is positive, negative, or zero.
num = int(input("enter any number: "))
if(num >= 1):
    print(f"the number is positive {num}")
elif(num < 0):
    print(f"the number is negative {num}")
else:
    print(f"the number is zero {num}")

#Print all numbers from 1 to 30 that are divisible by both 2 and 3.
for num in range(1,31):
    if(num % 2 == 0 and num % 3 == 0):
        print(num)

#Using a while loop, print numbers from 10 down to 1.
num = 10
while num >= 1 :
    print(num)
    num= num -1

#Ask the user for a number n and print all numbers from 1 to n that are divisible by 5 or 7.
n = int(input("enter any number: "))
for num in range(1,n):
    if(num % 5 == 0 or num % 7 == 0):
        print(num)

#Print a countdown from 50 to 1, but skip numbers divisible by 3.
num = 50
while num>=1:
    if(num % 3 != 0):
        print(num)
    num=num-1

#Ask the user for their age and print:
#“Child” if age < 12
#“Teen” if age 12–18
#“Adult” if age > 18
age = int(input("enter your age:"))
if(age < 12):
    print("you are a child")
elif(age >= 12 and age < 18):
    print("you are a teen")
else:
    print("you are an adult")

#Print all multiples of 3 between 1 and 100 and also count how many there are.
counter =0
for num in range(1,101):
    if(num % 3 == 0):
        counter+=1
        print(num)
print(f"total no of 3 are {counter}")
#Print numbers from 1 to 20 with this rule:
#“Fizz” for multiples of 3
#“Buzz” for multiples of 5
#“FizzBuzz” for multiples of both
for num in range(1,21):
    if(num % 3 == 0 and num % 5 == 0):
        print("FizzBuzz")
    elif(num % 3 == 0):
        print("Fizz")
    elif(num % 5 == 0):
        print("Buzz")
#Ask the user for a number n and print a multiplication table up to n.
n = int(input("enter a number : "))
i = 1
while i <= n:
    mul = 1
    while mul <= n:
        print(mul * i)
        mul += 1
    i += 1
    print()

#Print a pyramid pattern of numbers (e.g., 1, 1 2, 1 2 3…) up to 5 rows.
for i in range(1,6):
    count = 1
    while count <= i:
        print(count,end=" ")
        count += 1
    print()
#Ask the user for a number and check if it is a prime number using a loop.
num = int(input("enter a number: "))
cheak = True
for i in range(2,num):
    if(num % i == 0):
        cheak = False
if cheak :
    print(f"{num} is prime")
else :
    print(f"{num} is not a prime")
#Ask the user for two numbers and print all numbers between them divisible by 4.
num1 = int(input("enter 1st number : "))
num2 = int(input("enter 2nd number : "))

for i in range(num1,num2+1):
    if(i % 4 == 0):
        print(i, end = " ")

#Print the sum of all odd numbers from 1 to 100 using a loop.
summ = 0
for i in range(1,101):
    if i % 2 != 0:
        summ += i
print(f"sum of all odd numbers from 1 to 100 is {summ}")
"""