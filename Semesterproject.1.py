#Name:Owen Gunselman
#Class: 6th Hour
#Assignment: Semester Project 1

import random, time


#Due to weird time travelling circumstances beyond explanation, you find yourself in 2018 or so
#working for Larian Studios. Currently, they are working on the early prototypes of the hype
#upcoming game "Baldur's Gate 3". BG3 is a game that uses the Dungeons & Dragons 5th edition rules
#as its framework for gameplay. You have been given a basic dictionary of some of the main hero
#characters and some of the enemies they may face, and are tasked with making an early prototype
#of one of the party members fighting against an enemy until one of them hits zero HP (dies).

partyDict = {
    "Laezel" : {
        "HP" : 48,
        "Init" : 1,
        "AC" : 17,
        "AtkMod": 6,
        "Damage" : random.randint(1,6) + random.randint(1,6) + 3
    },
    "Shadowheart" : {
        "HP" : 40,
        "Init" : 1,
        "AC" : 18,
        "AtkMod": 4,
        "Damage" : random.randint(1,6) + 3,
    },
    "Gale" : {
        "HP" : 32,
        "Init" : 1,
        "AC" : 14,
        "AtkMod": 6,
        "Damage" : random.randint(1,10) + random.randint(1,10),
    },
    "Astarion" : {
        "HP" : 40,
        "Init" : 3,
        "AC" : 14,
        "AtkMod": 5,
        "Damage" : random.randint(1,8) + random.randint(1,6) + 4,
    }
}

enemyDict = {
    "Goblin" : {
        "HP" : 7,
        "Init" : 0,
        "AC" : 12,
        "AtkMod": 4,
        "Damage" : random.randint(1,6) + 2
    },
    "Orc": {
        "HP" : 15,
        "Init": 1,
        "AC" : 13,
        "AtkMod": 5,
        "Damage" : random.randint(1,12) + 3
    },
    "Troll": {
        "HP" : 84,
        "Init": 1,
        "AC" : 15,
        "AtkMod": 7,
        "Damage" : random.randint(1,6) + random.randint(1,6) + 4
    },
    "Mindflayer": {
        "HP" : 71,
        "Init": 1,
        "AC" : 15,
        "AtkMod": 7,
        "Damage" : random.randint(1,10) + random.randint(1,10) + 4
    },
    "Dragon": {
        "HP" : 127,
        "Init": 2,
        "AC" : 18,
        "AtkMod": 7,
        "Damage" : random.randint(1,10) + random.randint(1,10) + random.randint(1,8) + 4
    },
}

#Combat consists of these steps:

#1. Rolling for 'initiative' to see who goes first. This is determined by rolling a
#20-sided die (d20) and adding their initiative modifier (If the roll is the same,
#assume the hero goes first).

# 2. Rolling to attack. This is determined by rolling a 20-sided die (d20) and adding their
# attack modifier. The attack hits if it matches or is higher than the target's Armor Class (AC).
# If the d20 rolled to attack is an unmodified ("natural") 20, the attack automatically hits and
# the character deals double damage. If the d20 rolled to attack is an unmodified ("natural") 1,
# the attack automatically misses

# 3. If the attack hits, roll damage and subtract it from the target's hit points.

# 4. The second in initiative rolls to attack (and rolls damage) afterwards.

# 5. Repeat steps 2-5 until one of the characters is dead.
while partyDict["Laezel"]["HP"] > 0 and enemyDict["Mindflayer"]["HP"] > 0:
    player_turn = False
    if partyDict["Laezel"]["Init"] + random.randint(1,20) >= enemyDict["Mindflayer"]["Init"] + random.randint(1,20):
        print("Laezel's Turn")
        player_turn = True
    else:
        print("Mindflayer's Turn")
        player_turn = False
    player_atk_score=0
    player_atk_dice=0
    if player_turn == True:
        player_atk_score = random.randint(1,20)+partyDict["Laezel"]["AtkMod"]
        player_atk_dice = player_atk_score - partyDict["Laezel"]["AtkMod"]
        print(player_atk_score)
    enemy_atk_score=0
    enemy_atk_dice=0
    if player_turn == False:
        enemy_atk_score = random.randint(1,20)+enemyDict["Mindflayer"]["AtkMod"]
        enemy_atk_dice = enemy_atk_score - enemyDict["Mindflayer"]["AtkMod"]
        print(enemy_atk_score)

    hit_player = True
    if player_atk_dice == 20:
        partyDict["Laezel"]["Damage"] = partyDict["Laezel"]["Damage"] * 2
        hit_player = True
        print("Crit 2x")
    if player_atk_dice == 1:
        player_atk_score = 0
        hit_player = False
        print("Miss")

    hit_enemy = True
    if enemy_atk_dice == 20:
        enemyDict["Mindflayer"]["Damage"] = enemyDict["Mindflayer"]["Damage"] * 2
        hit_enemy = True
        print("Crit 2x")
    if enemy_atk_dice == 1:
        enemy_atk_score = 0
        hit_enemy = False
        print("Miss")

    if player_atk_score >= enemyDict["Mindflayer"]["AC"] and hit_player == True and player_turn == True :
        enemyDict["Mindflayer"]["HP"] = enemyDict["Mindflayer"]["HP"] - partyDict["Laezel"]["Damage"]
        print("Enemy HP",enemyDict["Mindflayer"]["HP"])
    if player_atk_score < enemyDict["Mindflayer"]["AC"] and player_turn == True :
        print("Miss")

    if enemy_atk_score >= partyDict["Laezel"]["AC"] and hit_enemy == True and player_turn == False :
        partyDict["Laezel"]["HP"] = partyDict["Laezel"]["HP"] - enemyDict["Mindflayer"]["Damage"]
        print("Player HP",partyDict["Laezel"]["HP"])
    if enemy_atk_score < partyDict["Laezel"]["AC"] and player_turn == False :
        print("Miss")
