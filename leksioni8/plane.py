class Plane:
    def __init__(self, company, type):
        self.company = company
        self.type = type

    def print_plane(self):
        print(f"{self.company} {self.type}")

    
    def fly(self):
        print("Plane is flying...")


p1 = Plane("Wizz", "Passangers Plane")
p1.print_plane()
p1.fly()

#Ryan Air , #Private Jet

        