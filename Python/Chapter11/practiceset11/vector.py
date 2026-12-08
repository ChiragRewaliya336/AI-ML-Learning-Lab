class TwoVector:
    def __init__(self,i,j):
        self.i = i
        self.j = j
class ThreeVector(TwoVector):
    def __init__(self, i, j,k):
        super().__init__(i, j)
        self.k = k