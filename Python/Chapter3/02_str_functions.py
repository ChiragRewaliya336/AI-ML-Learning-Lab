name = "Chirag"
print(len(name))
print(name.endswith("g"))
print(name.startswith("C"))
print(name.upper())
print(name.lower())
print(name.capitalize())
name2="Chirag12"
print(name2.isalnum()) #check if the string contains only alphabets and numbers
print(name.isalpha()) #check if the string contains only alphabets
print(name.isdigit()) # checks if the string contains only numbers
print(name.find("a"))
print(name.index("r"))
print(name.count("a"))
print(name.replace("Ch", "Vi"))
print(name.center(12, "*"))
print(name.ljust(10, "*"))
print(name.rjust(10, "*"))
print(name.zfill(10))
print(name.split("a"))
print(name.strip("C"))
