from abc import ABC, abstractmethod
#abstraction
class F1tyre(ABC):
    @abstractmethod
    def calculate_degradation(self, laps):
        pass
#encapsulation
class SoftTyre(F1tyre):
    def calculate_degradation(self, laps):
        self.laps = laps
        print("Soft Tyre Degradation in", laps,
               "laps is", laps*1.5, "%")

class MediumTyre(F1tyre):
    def calculate_degradation(self, laps):
            self.laps = laps
            print("Medium Tyre Degradation in", laps,
                   "laps is", laps*1.0, "%")

class HardTyre(F1tyre):
     def calculate_degradation(self, laps):
             self.laps = laps
             print("Hard Tyre Degradation in", laps,
                    "laps is", laps*0.6, "%")

soft = SoftTyre()
medium = MediumTyre()
hard = HardTyre()

soft.calculate_degradation(24)
medium.calculate_degradation(35)
hard.calculate_degradation(49)


    