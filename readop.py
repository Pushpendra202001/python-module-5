# Write a Python program that:
# 1.   Opens and reads a text file named sample.txt.
# 2.   Prints its content line by line.
# 3.   Handles errors gracefully if the file does not exist.
try:
    file1 = open("sample.txt","r")
except FileNotFoundError as e:
    print("Error: The file '"+e.filename+"' was not found")
else:
    print(file1.read())
