# Smartphone class example with constructor, attributes, and methods

class Smartphone:
    def __init__(self, brand, model, storage, battery):
        # Constructor initializes attributes
        self.brand = brand
        self.model = model
        self.storage = storage
        self.battery = battery

    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}... 📞")

    def charge(self, percent):
        self.battery += percent
        if self.battery > 100:
            self.battery = 100
        print(f"{self.brand} {self.model} charged to {self.battery}% 🔋")

    def __str__(self):
        return f"{self.brand} {self.model} | Storage: {self.storage}GB | Battery: {self.battery}%"

# Example objects
phone1 = Smartphone("Apple", "iPhone 14", 128, 75)
phone2 = Smartphone("Samsung", "Galaxy S23", 256, 50)

print(phone1)  
phone1.call("123-456-789")
phone2.charge(30)
print(phone2)


# Inheritance example
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, battery, cooling_system):
        super().__init__(brand, model, storage, battery)  # call parent constructor
        self.cooling_system = cooling_system

    def play_game(self, game):
        print(f"{self.brand} {self.model} is playing {game} with {self.cooling_system} cooling 🎮")

