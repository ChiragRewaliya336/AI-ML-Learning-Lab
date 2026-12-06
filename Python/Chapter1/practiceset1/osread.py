import os
# Get current directory
print("Current Directory:", os.getcwd())

# Specify directory path
path = "D:/Python/Chapter1"

# Print directory contents
print("\nContents of Directory:")

for item in os.listdir(path):
    print(item)
