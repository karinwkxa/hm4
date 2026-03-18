class Human:
    def __init__(self, name, gen, age, race, job=None):
        self.name = name
        self.gen = gen
        self.age = age
        self.race = race
        self.job = job
        self.children = []
        self.animals = []
        self.partner = None
        self.money = 0

    def marry(self, partner):
        self.partner = partner
        print(f"{self.name} married {partner.name}")

    def add_child(self, child):
        self.children.append(child)
        print(f"{self.name} now has a child {child.name}")

    def add_animal(self, animal):
        self.animals.append(animal)
        print(f"{self.name} adopted a {animal.type}")

    def work(self):
        if self.job:
            earned = self.job.get_salary()
            self.money += earned
            print(f"{self.name} worked as {self.job.title} and earned {earned}. Total money: {self.money}")
        else:
            print(f"{self.name} has no job!")


class Child(Human):
    def __init__(self, name, gen, age, race):
        super().__init__(name, gen, age, race)
        self.pet = None

    def get_pet(self, animal):
        self.pet = animal
        print(f"{self.name} got a pet {animal.type}")

    def feed_pet(self):
        if self.pet:
            print(f"{self.name} feeds the {self.pet.type}")

    def grow(self):
        self.age += 1
        print(f"{self.name} is now {self.age} years old")


class Animal:
    def __init__(self, type, age, description):
        self.type = type
        self.age = age
        self.description = description

    def bite_owner(self):
        print(f"The {self.type} bites the owner")


class Job:
    def __init__(self, title, salary):
        self.title = title
        self.salary = salary

    def get_salary(self):
        return self.salary


builder_job = Job("Builder", 100)
doctor_job = Job("Doctor", 150)

nick = Human("Nick", "male", 54, "human", builder_job)
kate = Human("Kate", "female", 51, "human", doctor_job)

nick.marry(kate)

tom = Child("Tom", "male", 10, "human")
nick.add_child(tom)

cat = Animal("Cat", 3, "Grey")
nick.add_animal(cat)

tom.get_pet(cat)
tom.feed_pet()
tom.grow()

nick.work()
kate.work()