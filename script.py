# Create the Hero Class
class Hero:
    """A brave RPG hero character"""
    def __init__(self, name, health, attack):
        self.name = name
        self.health = health
        self.attack = attack
        self.is_alive = True

    def __str__(self):
        return f"Hero Data: Name: {self.name}, Attack: {self.attack}, Health: {self.health}, Alive: {self.is_alive}"


# making 3 unique heroes with the same
# bluprint "Hero"
hero_aria = Hero("Aria", 100, 25)
hero_leia = Hero("Leia", 150, 50)
hero_worf = Hero("Worf", 175, 38)

print(hero_aria)
print()
print(hero_leia)
print()
print(hero_worf)


class Monster:
    def __init__(self, name, type, health):
        self.name = name
        self.type = type
        self.health = health

azathoth = Monster("Azathoth", "Elder God", 99999)
goomba = Monster("Goomba", "Bad Mushroom", 1)

print(azathoth)
print()
print(goomba)

