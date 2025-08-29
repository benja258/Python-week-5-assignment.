# Assignment 1: Superhero
class Superhero:
    def __init__(self, name, power, city):
        self.name = name
        self.power = power
        self.city = city

    def introduce(self):
        print(f"I am {self.name} from {self.city}, and my power is {self.power}!")

    def fight_crime(self):
        print(f"{self.name} is fighting crime in {self.city}!")

class FlyingSuperhero(Superhero):
    def __init__(self, name, power, city, flight_speed):
        super().__init__(name, power, city)
        self.flight_speed = flight_speed

    def fly(self):
        print(f"{self.name} is flying at {self.flight_speed} km/h 🕊️")

    def fight_crime(self):
        print(f"{self.name} swoops down from the sky to stop crime! 🌟")

hero1 = Superhero("Shadow", "Invisibility", "Gotham")
hero2 = FlyingSuperhero("SkyBolt", "Electric Powers", "Metropolis", 300)

hero1.introduce()
hero1.fight_crime()
hero2.introduce()
hero2.fly()
hero2.fight_crime()

print("\n" + "-"*50 + "\n")

# Assignment 2: Vehicles
class Car:
    def move(self):
        print("Driving on the road 🚗")

class Plane:
    def move(self):
        print("Flying in the sky ✈️")

class Boat:
    def move(self):
        print("Sailing on the water ⛵")

vehicles = [Car(), Plane(), Boat()]

for vehicle in vehicles:
    vehicle.move()
