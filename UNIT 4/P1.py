class Ferrari:
    def Lewis(self):
        return 229 #championship points

    def Charles(self):
        return 215 #championship points

f1 = Ferrari()

if f1.Lewis() > f1.Charles():
    print("Lewis should be given better priorities")
else:
    print("Charles should be given better strategies")
