import JSON_loader

class Item:
    def __init__(self, name:str, value:int, description:str, heal:int=0, defense:int=0, mana:int=0, attack:int=0):
        self.name = name
        self.value = value
        self.description = description
        self.heal = heal
        self.defense = defense
        self.mana = mana
        self.attack = attack


class Consumable(Item):
    def __init__(self, name: str, value: int, description: str, heal:int=0, defense:int=0, mana:int=0, attack:int=0):
        super().__init__(name, value, description,heal,defense,mana,attack)

    @classmethod
    def from_dict(cls, name, data):
        return cls(
            name=name,
            heal=data.get("heal", 0),
            mana=data.get("mana", 0),
            value=data.get("value", 0)
        )

    def use(self):
        JSON_loader.loadJSON("Consumable.json")
        Consumable.from_dict(self.name, attrs)

