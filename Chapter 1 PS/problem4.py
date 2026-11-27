import os

# Specify the directory path
directory = "C:/"

# List all files and folders
contents = os.listdir(directory)

# Print the contents
print("Contents of the directory are:")

for item in contents:
    print(item)
