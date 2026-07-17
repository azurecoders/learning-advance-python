#
# * Open a file

# file = open("notes.txt")
# print(file)

# * Read a file

# file = open("notes.txt")
# print(file.read())
# file.close()  # ~ Closing is necessary

# * Read one line

# file = open("notes.txt")
# print(file.readline())
# print(file.readline())
# file.close()

# * Read all lines -> Returns lines in array

# file = open("notes.txt")
# print(file.readlines())
# file.close()

# * Write Mode

# file = open("notes.txt", "w")
# file.write("New Content")
# file.close()

# * Append Mode

# file = open("notes.txt", "a")
# file.write("\nHave you learned anything new today?")
# file.close()

# * Create a file

# & Raises FileExistsError if the file already exists

# try:
#     file = open("data.txt", "x")
# except FileExistsError as e:
#     print(e)

#! Best Practices

# with open("notes.txt", "r") as file:
# print(file.read())

# # * Read Line By Line

# with open("notes.txt", "r") as file:
#     for line in file:
#         print(line.strip())

# ^ Real World Example

name = input("Enter your name: ")

with open("users.txt", "a") as file:
    file.write(name + "\n")
