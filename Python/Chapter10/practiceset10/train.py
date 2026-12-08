import random
class Train:
    def __init__(self,trainNo):
        self.trainNo = trainNo
    
    def book(self,fro,to):
        print("Train is booked in train no: ",self.trainNo," from ",fro," to ",to)

    def status(self):
        print(f"Train no: {self.trainNo} is running on time....")

    def fair(self,fro,to):
        print(f"Ticket fair in train no: {self.trainNo} from {fro} to {to} is {random.randint(22,55)}")

t = Train(12399)
t.book("Delhi","Vaishno Devi Katra")
t.status()
t.fair("Delhi","Vaishno Devi Katra")
