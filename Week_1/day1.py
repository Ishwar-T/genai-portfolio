"""
#Write a program to input your name and age, and print:

name = input("enter your name = ")
age = input("enter your age = ")

print("your name is "+ name + " and you are "+ age +" old")


#Take 2 numbers as input and print their:
#Sum
#Difference
#Product
#Division result

num1 = int(input("enter 1st number "))
num2 = int(input("enter 2nd number "))

sum = num1+num2
difference = num1 - num2
product = num1*num2
division = num1/num2

print("sum ", sum)
print("difference ", difference)
print("product ",product)
print("division ", division)


#Input a number and print whether it’s even or odd.
num = int(input("enter a number "))

if(num%2 == 0):
    print("the number ",num," is even",)
else:
    print("the number ",num," is odd",)


# Convert Celsius to Fahrenheit. Formula: F = C * 9/5 + 32
temp = int(input("enter celsius temp to convert it into fahrenheit "))

F = temp * 9/5 + 32
print(temp,"celsious temprature in fahrenhiet is",F,"Fahrenheit")

# Swap two variables without using a third variable.
a = 10
b = 20

a,b = b,a
print("a",a , "b ",b)
"""

#Simple Interest Calculator
#Input: principal, rate, time
#Output: simple interest using formula: SI = (P * R * T) / 100.

principle = int(input("enter principle amount "))
intrest_rate = int(input("enter Intrest_rate amount "))
time = int(input("enter time in years "))

SI = (principle * intrest_rate * time)/100
print(f"the simple intrest amount is {SI}")

#Square & Cube of a Number
#Input: any number
#Output: its square and cube.

number = int(input("enter any positive number "))
square = number * number
cube = number * number * number
print(f"the square of a number if {square} and the cube of a number is {cube}")


#area and Perimeter of Rectangle
#Input: length, breadth
#Output: area and perimeter.
length = int(input("enter length of a trangle "))
breadth = int(input("enter breadth of a trangle "))

area = length * breadth
perimeter = (length + breadth)*2

print(f"area of rectangle is {area} and perimeter of rectangle is {perimeter}")

#BMI Calculator
#Input: weight (kg), height (meters)
#Output: BMI = weight / (height * height)

weight = float(input("enter your weight in kg"))
height = float(input("enter your height in meters"))

BMI = weight/(height*height)
print(f"your BMI is {BMI}")

#Seconds Converter
#Input: number of seconds (e.g., 5000)
#Output: hours, minutes, seconds (e.g., 1h 23m 20s).

seconds = int(input("enter seconds"))
s = seconds%60
m = int((seconds - s)/60)
h = int(m/60)
print(f"seconds {s}")
print(f"minits {m}")
print(f"hours {h}")

