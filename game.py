import sys

import gameMethods
from entities import Character
from gameMethods import searchMonster, random_monster_battle

#Global Variables
#Paleta Cores Texto
VERDE = "\033[1;32;40m"  # Negrito, Verde, Fundo Preto
VERMELHO = '\033[31m'
RESET = "\033[0;0m"  # Reseta a cor

#Personagem
character = Character.load_character()

##Game

if character is None:
    print("-" * 30)
    print("  SISTEMA: PERSONAGEM NÃO ENCONTRADO  ")
    print("-" * 30)
    print()
    print(f"{VERDE}--- DESEJAS CRIAR UM PERSONAGEM? S/N ---{RESET}")
    choice = input()
    match choice:
        case "S" :
           character = gameMethods.createCharacter()
           character.save_character()
        case "N":
            sys.exit()
        case _:
            print(f"{VERMELHO} Escreva uma opção da próxima vez. {RESET}")
            sys.exit()
else:
    print(f"{VERDE}--- PERSONAGEM ENCONTRADO! NOME: {character.name} ---{RESET}\n")

##MENU
while True:
    print(f"{VERDE}--- {character.name} ESCOLHA UMA AÇÃO ---{RESET} \n 1.Procurar um monstro \n 1.Loja \n 3.Salvar \n 4.Quit")
    choice = int(input())
    match choice:
        case 1 :
            gameMethods.combat(character)
        case 3 :
            character.save_character()
        case 4 :
            character.save_character()
            sys.exit()
        case _:
            print(f"{VERMELHO}Escolha uma opção válida.... burrão.{RESET}")