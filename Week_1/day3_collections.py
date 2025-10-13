"""
Task: Store 5 book names in a list and print them in uppercase.
👉 Example flow:
Create a list books = ["harry potter", "atomic habits", "deep work", "ikigai", "rich dad poor dad"]
Loop through each book name.
Print it in uppercase using .upper().


books = ["deep work","atomic habit","are of seduction","ego is enemy","subtal art of not giving a fuck"]

for i in books:
    print(i.upper(),end = ", ")

#Lists, Dictionaries & Strings

#1. Lists
#Store 10 numbers in a list and print only the even ones.
num = [1,2,3,4,5,6,7,8,9,10]
for i in num:
    if(i % 2 == 0):
        print(i, end = ",")

#Store 5 fruits in a list and print them in reverse order.

fruits = ["Mango","Banana","Apple","Papaya","Chiku"]
print(fruits[::-1])

#Add a new item to the list and then remove one item.

fruits = ["Mango","Banana","Apple","Papaya","Chiku"]
fruits.append("Watermelon")
fruits.remove("Papaya")
print(fruits)

#Find the largest and smallest number in a list.
num = [3,2,1,7,10,6,4,5,9,8]

largest = num[0]
smallest = num[0]

for i in num:
    if(largest <= i):
        largest = i
    if(smallest >= i):
        smallest = i
print(f"the largest element in num is: {largest}")
print(f"the smallest element in num is: {smallest}")



# 2. Dictionaries
#Create a dictionary of 3 students with their ages. Print only the names.
students = {"ishwar":25,"kishor":30,"puja":34}

for i in students:
    print(i)

#Add a new student, update one student’s age, and delete another student.

students = {"ishwar":25,"kishor":30,"puja":34}
students["parth"] = 6 # student added 
students.update({"ishwar": 26}) # age updated
students.pop("kishor") # student deleted
print(students)

#Print all keys and all values separately.
students = {"ishwar":25,"kishor":30,"puja":34}

for x in students:
    print(x, end = ",")
print()
for x in students:
    print(students[x], end = ",")

# 3. Strings
#Ask the user to enter a string and print it in reverse.
name = input("enter your name : ")
print(name[::-1])

#Count how many vowels are in a string.

vowels = ['a','e','i','o','u','A','E','I','O','U']
count = 0
name = input("enter your full name : ")
for i in name:
    if i in vowels:
        count += 1
print(f"total numbers of vowels in a string is {count}")

#Count how many unique vowels are in a string.
vowels = ['a','e','i','o','u']
count = 0
name = input("enter your full name : ").lower()
for i in name:
    if i in vowels:
        count += 1
        vowels.remove(i)
print(f"total numbers of vowels in a string is {count}")

#Check if a string is a palindrome (same forward and backward).
string = input("enter any string to cheak if its palindrome or not : ").lower()
i = 0
j = len(string) -1
check = True
while i < j:
    if(string[i] != string[j]):
        check = False
        break
    i += 1
    j -= 1
if check:
    print("string is palindrome")
else:
    print("string is not palindrome")

#Replace all spaces in a string with underscores.
name = input("enter your full name : ")
name = name.replace(' ','_')
print(name)
"""

"""
4. Mini Project (combine all)
Create a small Library Manager:
Store 5 books (title, author, year).
Print all titles in UPPERCASE.
Let user add a new book.
Print total number of books after adding.
"""