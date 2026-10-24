class Mercedes:
    constr_chmp_points = 578 # class Variable

    def __init__(self, name, points):
        self.name = name    #instance variables
        self.points = points 

    def display(self):
        print("\nMercedes Driver :", self.name)
        print("Championship Points :", self.points)
        print("Total Team Points:", Mercedes.constr_chmp_points)


m1 = Mercedes("Kimi Antonelli", 340)
m1.display()

m2 = Mercedes("George Russel", 238)
m2.display()
        
