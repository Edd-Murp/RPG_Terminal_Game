#Paleta Cores Texto
import pandas

import JSON_loader
from entities import Character, Monster
import random

COR = "\033[1;32;40m"  # Negrito, Verde, Fundo Preto
RESET = "\033[0;0m"  # Reseta a cor

def createCharacter():
    print("Digite o nome de seu(a) herói(a): ")
    name = input()
    print("Qual é a idade dele?")
    age = int(input())
    if age <= 100:
        print("Bem velho ele.... coitado >:) \n")
    character = Character(name,age, 100, 100, 10, 0, 10, 1,10)
    print(f"{COR}--- PERSONAGEM CRIADO ---{RESET}")
    return character

def searchMonster(monster_name:str, rarity:str):
    monsters = JSON_loader.loadJSON("Enemies.json")
    monster = monsters[rarity][monster_name]
    if monster["name"] != monster_name:
        return None
    else:
        monster = monsters[rarity][monster_name]
        age = random.randint(0,100)
        return Monster(monster["name"], age, monster["health"], monster["mana"], monster["toughness"], monster["armor"], monster["speed"], monster["attack"] )


def random_monster_battle():
    monsters = JSON_loader.loadJSON("Enemies.json")
    monster_rarity = list(monsters.keys())
    num = random.randint(0, 100)
    if num < 75:
       monster_rarity = "Common"
    elif 75 < num < 99:
        monster_rarity = "Rare"
    elif 99 < num < 100:
        monster_rarity = "Rare"
    else:
        monster_rarity = "Common"

    monster_list = monsters[monster_rarity]
    monster = random.choice(list(monster_list))
    monster = searchMonster(monster, monster_rarity)

    rarity = random.randint(0,100)

    if rarity <= 74:
        return monster
    elif rarity >= 75 < 99:
        monster.health *= 1.3
        monster.max_health *= 1.3
        monster.mana *= 1.3
        monster.max_mana *= 1.3
        monster.toughness *= 1.3
        monster.speed *= 1.3
        monster.attack *= 1.3
        return monster
    elif rarity <= 99:
        monster.health *= 2
        monster.max_health *= 2
        monster.mana *= 2
        monster.max_health *= 2
        monster.toughness *=2
        monster.speed *= 2
        monster.attack *= 2
        return monster
    else:
        return None

def get_speedest(monster:Monster, character:Character):
    if monster.speed <= character.speed:
        speedest = character
        return speedest
    else:
        speedest = monster
        return speedest

def combat(character):
    monster = random_monster_battle()
    if monster is None:
        print("\n WTF nenhum monstro encontrado? Erro: monstro não existe!")

    else:
        print(f"Um {monster.name} selvagem apareceu!\n")
        speedest = get_speedest(monster, character)
        if speedest.name == character.name:
            queue = [character,monster]
        else:
            queue = [monster,character]
        while monster.is_alive or character.is_alive:
            for monster in queue:
                monster.has_attacked = False
                character.has_attacked = False
                if monster.name == character.name:
                    print(f"{COR}{character.name} o que vai fazer?{RESET}\n")
                    choice = int(input("1. Atacar.... só tem essa opção msm KKKKK\n"))
                    match choice:
                        case 1:
                            character.action_attack(monster)
                            print(f"{monster.name} tem {monster.health} restante!\n")
                            if monster.is_alive is False or character.is_alive is False:
                                break
                        case _:
                            print("Digite uma opção TT\n")
                else:
                    print(f"\nO {monster.name} te ATACA!")
                    print(f"{character.name} tem {character.health} restante!\n")
                    monster.action_attack(character)



    return None