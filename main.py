class Hospital:
    city = "Toshkent"

    def __init__(self, name, doctors):
        self.name = name
        self.doctors = doctors

    def show_info(self):
        print(f"Kasalxona: {self.name}")
        print(f"Shifokorlar: {self.doctors}")


h1 = Hospital("Shifo", 120)
h2 = Hospital("Medion", 80)

h1.show_info()
print("----------")
h2.show_info()
