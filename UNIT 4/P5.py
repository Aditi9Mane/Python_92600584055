class SingaporeGP:
    def singapore_gp(self, name, position):
        self.name = name
        self.position = position
        print("Driver", self.name, "finished at", self.position, "in Singapore GP.")

class Driver(SingaporeGP):
    def points_scored(self):
        if self.position == 1:
            print("Scored points 37")
        elif self.position == 2:
            print("Scored points 25")
        elif self.position == 3:
            print("Scored points 18")
        else:
            print("Position out of score.")

print("Single Inheritance")
d1 = Driver()
d1.singapore_gp("Kimi", 2)
d1.points_scored()

class AustinGP:
    def driver_points(self, APpoints):
        self.APpoints = APpoints

class Singapore_GP:
    def driver_pointss(self, SPpoints):
        self.SPpoints = SPpoints

class DriverChampionship(AustinGP, Singapore_GP):
    def driverpoints(self, name):
        self.name = name
        ChampionshipPoints = self.APpoints + self.SPpoints
        print("Championship points of driver", self.name, 
              "after Singapore and Austin Grand Prix", ChampionshipPoints)

print("\nMultiple Inheritance")
D1 = DriverChampionship()
D1.driver_points(10)
D1.driver_pointss(25)
D1.driverpoints("George Russel")

class Austin_GP:
    def GP_points(self, GPpoints):
        self.GPpoints = GPpoints

class Kimi_Antonelli(Austin_GP):
    def DriverPoints(self, Kpoints):
        self.Kpoints = Kpoints

class DriverChampionship(Kimi_Antonelli):
    def ChampionshipPoints(self):
        Total_Championship_Points = self.Kpoints + self.GPpoints
        print("Driver Championship Points of Kimi Antonelli after Austin GP", Total_Championship_Points)

print("\nMulti-Level Inheritance")
Kimi = DriverChampionship()
Kimi.GP_points(37)
Kimi.DriverPoints(340)
Kimi.ChampionshipPoints()


        