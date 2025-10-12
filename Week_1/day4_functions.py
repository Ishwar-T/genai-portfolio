
# Write a function to find the largest of three numbers.
def largest_of_three(num1,num2,num3):
    if(num1>=num2 and num1>=num3):
        return f"{num1} is largest"
    elif(num2 >= num3 and num2 >= num1):
        return f"{num2} is largest"
    else:
        return f"{num3} is largest"

large = largest_of_three(int(input("enter num1: ")),int(input("enter num2: ")),int(input("enter num3: ")))
print(large)

# Write a function that takes a list and returns the sum of all elements.
l_number = [10,3,5,6,22,64,78]
def sum_numbers(num_list):
    s1 = 0
    for i in num_list:
        s1+=i
    return s1      
print(sum_numbers(l_number))  

#Write a function to count vowels in a string.
def count_vowels(s1):
    vowels = ['a','e','i','o','u','A','E','I','O','U']
    count = 0
    for i in s1:
        if i in vowels:
            count += 1
    return f"total numbers of vowels in a string is {count}"
print(count_vowels("Ishwar"))

#Write a function that returns whether a number is even or odd.
def even_odd_checker(num):
    if(num % 2 == 0):
        return f"{num} is even"
    else:
        return f"{num} is odd"
print(even_odd_checker(0))

#Write a function that prints multiplication table of a number.
def table(num):
    for i in range(1,11):
        print(f"{num}*{i} = {num*i}")
table(6)
 
#Write a function to reverse a string.
def reverse_str(name = input("enter your name : ")):
    return name[::-1]
print(reverse_str())

#Write a function that returns both the minimum and maximum from a list.
num = [3,2,1,7,10,6,4,5,9,8]
def large_and_small(num):

    largest = num[0]
    smallest = num[0]

    for i in num:
        if(largest <= i):
            largest = i
        if(smallest >= i):
            smallest = i
    return f"the largest element in num is: {largest} and the smallest element in num is: {smallest}"

print(large_and_small(num))

#Write a recursive function to print numbers from n down to 1.
def rec(num):
    if num == 0:
        return
    print(num, end = " ")
    rec(num-1)
rec(10)

#Write a function that checks if a string is palindrome.

def check_reverse(str):
    if str == str[::-1]:
        return f"{str} is palindrome"
    else:
        return f"{str} is not palindrome"
print(check_reverse(input("enter a string ")))


#Write a function that converts Celsius to Fahrenheit.
def cal_temp(temp):
    F = temp * 9/5 + 32
    return f"{temp} celsious is equal to {F} Fahrenheit"
print(cal_temp(int(input("enter temp in celcius :"))))
