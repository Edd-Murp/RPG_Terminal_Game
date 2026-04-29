# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.
import JSON_loader


class Entities:
    def __init__(self, name:str, age:int, health:float, mana:int, toughness:float, armor:int, speed:int, attack:float,initiative:int=1):
        self.name = name
        self.age = age
        self.health = health
        self.max_health = health
        self.mana = mana
        self.max_mana = mana
        self.toughness = toughness
        self.armor = armor
        self.speed = speed
        self.attack = attack
        self.initiative = initiative
        self.has_attacked = False
        self.spelled = False
        self.is_alive = True
        self.effected = None
        self.inventory = {}


    #Metodos do Balacubaco

    #Metodo de ataque
    def action_attack(self, target):
        if target is not None:
           target.health -= self.attack/(1+ (self.armor/100) + (self.toughness/90))
           self.has_attacked = True
           print(f"The {target.name} attacks {self.attack/(1+ (self.armor/100) + (self.toughness/90))} damage!")
           if target.health <= 0:
               target.is_alive = False
               print(f"The {target.name} is died!")
        else:
            print(f"The {self.name} is Confusing, Wtf is going on?")

    #Metodo de defesa
    def defend(self, attacking:"Entities" = None):
        if attacking is not None:
            self.health -= attacking.attack/(2+ (self.armor/100) + (self.toughness/90))
            attacking.has_attacked = True
            if self.health <= 0:
                self.is_alive = False
        else:
            print(f"The {attacking.name} is defending for what?!!!")





class Character(Entities):

    def __init__(self, name: str, age: int, health: float, mana: int, toughness:float, armor:int,
                 speed: int, initiative: int, attack: float):
        super().__init__(name, age, health, mana, toughness, armor, speed, initiative, attack)

    @classmethod
    def character_contructor_2(cls, name: str, age: int,
                       health: float, max_health: float,
                       mana: int, max_mana: int,
                       toughness: float, armor: int,
                       speed: int, initiative: int,
                       attack: float, inventory: dict):

        obj = cls(name, age, health, mana,
                  toughness, armor, speed,
                  initiative, attack)

        # sobrescreve os valores extras
        obj.max_health = max_health
        obj.max_mana = max_mana
        obj.inventory = inventory

        return obj


    def save_character(self):
        data = {
            "name": self.name,
            "age": self.age,
            "health": self.health,
            "max_health": self.max_health,
            "mana": self.mana,
            "max_mana": self.max_mana,
            "toughness": self.toughness,
            "armor": self.armor,
            "speed": self.speed,
            "initiative": self.initiative,
            "attack" : self.attack,
            "inventory" : self.inventory
        }
        JSON_loader.saveJSON("Character.json" , data)

    @classmethod
    def load_character(cls):
       data = JSON_loader.loadJSON("Character.json")
       if data is None:
           return None
       else:
            return Character.character_contructor_2(data["name"],data["age"],data["health"],data["max_health"],data["mana"],data["max_mana"], data["toughness"],data["armor"],data["speed"],data["initiative"],data["attack"], data["inventory"])


    # Metodo de usar item
    def use_item(self, item):
        if item.get_item(self, item) is not None:
            self.inventory[item.name].quantity -= 1
            item.apply_effect(self, item.effect)

        else:
            print(f"The {item.name} has not been used")

class Monster(Entities):
    def __init__(self, name: str, age: int, health: float, mana: int, toughness: float, armor: int, speed: int, attack: float):
        super().__init__(name, age, health, mana, toughness, armor, speed, attack, initiative=1)


