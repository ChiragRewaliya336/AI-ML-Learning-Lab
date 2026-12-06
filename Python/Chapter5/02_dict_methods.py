marks ={
    "Chirag":90,
    "Rohan":80,
    "Skillf":70,
    0:"Zero"
}
print(marks)
print(marks.keys())
print(marks.values())
print(marks.items())
marks["Rohan"]=0
print(marks)
marks.update({"Rohan":100,"Mahir":85})
print(marks)
print(marks.get("Rohan"))
print(marks.get("Shivika")) #print none
marks.pop("Rohan")
print(marks)
marks.popitem()
print(marks)
marks.clear()
print(marks)