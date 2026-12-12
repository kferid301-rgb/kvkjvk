import random


class Pet:
    def __init__(self, name):
        self.name = name
        self.satiety = 50

    def eat(self):
        self.satiety += 30
        print(f"{self.name} поел.")


class Human:
    def __init__(self, name, pet):
        self.name = name
        self.pet = pet      # объект другого класса
        self.money = 50

    def work(self):
        self.money += 20
        print(f"{self.name} заработал деньги.")

    def feed_pet(self):     # общение с питомцем
        self.money -= 10
        print(f"{self.name} кормит {self.pet.name}.")
        self.pet.eat()

    def live_day(self):
        if self.pet.satiety < 30 and self.money >= 10:
            self.feed_pet()
        else:
            random.choice([self.work, self.work, self.feed_pet])() \
                if self.money >= 10 else self.work()
        self.pet.satiety -= 10
        print(f"Деньги: {self.money}, сытость питомца: {self.pet.satiety}")


human = Human("Ник", Pet("Бобик"))

for day in range(1, 8):
    print(f"\nДень {day}")
    human.live_day()