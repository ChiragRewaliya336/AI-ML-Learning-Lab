friends =["Apple","Banana","Cherry",5,345.06,True]
print(friends)
print(friends[0])
friends[0] = "Mango"
print(friends)
print(friends[0:3])
print(friends[0:])
print(friends[:])
print(friends[:6])
friends.append("Orange")
print(friends)
# print(friends.sort()) gives error because list has different data types
print(friends.insert(2,"Grapes"))
print(friends)
friends.pop()
print(friends)
friends.remove("Grapes")
print(friends)