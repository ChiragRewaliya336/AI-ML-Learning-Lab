from typing import List, Union, Tuple, Dict

# 1. List: Stores multiple values of the same type
marks: List[int] = [85, 90, 95]

# 2. Union: Allows more than one data type
student_id: Union[int, str] = "ST101"

# 3. Tuple: Stores a fixed collection of values
student: Tuple[str, int] = ("Chirag", 20)

# 4. Dict: Stores key-value pairs
details: Dict[str, Union[str, int]] = {
    "name": "Chirag",
    "age": 20,
    "college": "SRM"
}

print("Marks:", marks)
print("Student ID:", student_id)
print("Student:", student)
print("Details:", details)


n : int =5
name : str ="Chirag"
def sum(a:int , b:int)->int:
    return a+b
sum(3,4)