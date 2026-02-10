# create a new file
new_file = open('New_File.txt', 'x')
new_file.close()

# check is a file exists
import os
print ("Checking if file exists or not:")
if os.path.exists("my_file.txt"):
    os.remove("my_file.txt")
else:
    print("The file does not exist")

# create a new file if it does not exist
my_file = open("my_file.txt", "w")
my_file.write("This is a new file created using Python.")
my_file.close()

# delete file named codingal
os.remove("Codingal.txt")

# delete the folder
os.rmdir("Folder")