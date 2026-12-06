d=(1,2,3,"Chirag",True,False,3.4)
no=d.count(3)
print(no)
# Basic operations
print("Tuple:", d)
print("Length:", len(d))
print("Type:", type(d))
print("First element:", d[0])
print("Last element:", d[-1])

# Slicing
print("Slicing:", d[1:4])
print("Reverse:", d[::-1])

# Tuple methods
print("Count:", d.count(3))
print("Index:", d.index("Chirag"))

# Membership
print("Present:", 3 in d)
print("Not present:", 10 not in d)

# Concatenation
a = (10, 20)
b = (30, 40)
print("Concatenation:", a + b)

# Repetition
print("Repetition:", a * 2)

# Unpacking
x = (10, 20, 30)
p, q, r = x
print("Unpacking:", p, q, r)

# Conversion
print("Tuple to list:", list(d))
print("List to tuple:", tuple([10, 20, 30]))

# Maximum, minimum and sum
n = (10, 20, 30, 40)
print("Maximum:", max(n))
print("Minimum:", min(n))
print("Sum:", sum(n))