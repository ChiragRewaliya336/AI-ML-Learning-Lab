dict={}
i=1
while i<=4:
    name = input("Enter name: ")
    lang = input("Enter Language: ")
    dict.update({name:lang})
    i+=1
print(dict)