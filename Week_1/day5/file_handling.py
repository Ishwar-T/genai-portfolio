"""
# Create a text file called poem.txt and write 5 lines into it.
with open("poem.txt","w") as f:
    f.write("this is line 1 \n")
    f.write("this is line 2 \n")
    f.write("this is line 3 \n")
    f.write("this is line 4 \n")
    f.write("this is line 5 \n")

# Read the file and print its contents line by line.
with open("poem.txt","r") as f: 
    while True :
        line = f.readline()
        if not line  :
            break
        print(line.strip())

# simple version
# with open("poem.txt", "r") as f:
#    for line in f:
#        print(line.strip())

# Count how many words are in the file.
with open("poem.txt","r") as f:
    word = f.read().split()
    count = 0
    for i in word:
        count+=1
    print(count)

# Count how many times the word “line” appears.
with open("poem.txt","r") as f:
    word = f.read().lower().replace(',','').replace('.','').split()
    print(word.count('line'))

# Create a dictionary that stores each unique word and its count.
with open("poem.txt","r") as f :
    word = f.read().lower().replace(',','').replace('.','').split()
    word_count = {}
    for i in word :
        if i in word_count:
            word_count[i] += 1
        else:
            word_count[i] = 1
    print(word_count)

# Write a function that takes a filename and prints the longest word inside it.
with open("poem.txt","r") as f :
    word = f.read().split()
    largest = word[0]
    for i in word:
        if(len(i)>len(largest)):
            largest = i
    print(largest)
# Write a function that copies all contents from one file to another.
with open("poem.txt","r") as first , open("second_file.txt","w+") as second:
    for i in first:
        second.write(i)


# Use os module to print all files in your current directory.
import os
current_dir = os.getcwd()
print("Current Directory:", current_dir)

# List all files in the current directory
files = os.listdir(current_dir)

# Print only files (ignore directories)
for f in files:
    if os.path.isfile(os.path.join(current_dir, f)):
        print(f)
"""
# Use datetime module to print today’s date and time.
import datetime

print(datetime.datetime.now())
