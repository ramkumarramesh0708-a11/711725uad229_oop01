class Team:
    def __init__(self, name):
        self.name = name
        self.members = []   # a new list for each team

    def add(self, person):
        self.members.append(person)


red = Team("Red")
blue = Team("Blue")

red.add("Asha")
blue.add("Ravi")

print(red.members)
print(blue.members)