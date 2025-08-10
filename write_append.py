# 1.   Takes user input and writes it to a file named output.txt.
# 2.   Appends additional data to the same file.
# 3.   Reads and displays the final content of the file.
txt = input("Enter text to write to the file:")
file1  = open("output.txt","w")
file1.write(txt+"\n")
file1.close()
file1.close()

print("Data successfully written to "+file1.name+".")
file1.close()
txt2 = input("Enter additional text to append:")
file2 = open("output.txt","a")
file2.write(txt2)
print("Data successfully append")
file2.close()
try:
    file3 = open("output.txt","r")
except FileNotFoundError:
    print("File not found")
else:
    print(file3.read())
    file3.close()


