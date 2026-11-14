import random

p1_health = 100
p2_health = 100

attack_damage = 8
defend_points = 6
heal_restore = 8

print("Wizard fight!")

turn = 1
while p1_health > 0 and p2_health > 0:
    print("Turn ", turn)
    print("Player 1 health:", p1_health)
    print("Player 2 health:", p2_health)

    p1_choice = input("Player 1 choice (A == Attack, D == Defend, H == Heal):")
    p2_choice = 'A'
    if p1_choice == 'A' or p1_choice == 'a':
        if p2_health < 50:
            p2_choice = 'H'
        else: 
            p2_choice = 'A'
    if p1_choice == 'D' or p1_choice == 'd':
        p2_choice = 'H'
    print("Player 2 chooses ", p2_choice)
    
    p1_damage = 0
    p2_damage = 0

    if p1_choice == "A" or p1_choice == "a":
        p2_damage += random.randint(attack_damage-5, attack_damage+5)
    elif p1_choice == "H" or p1_choice == "h":
        p1_health += random.randint(heal_restore-5, heal_restore+5)
    elif p1_choice == "D" or p1_choice == "d":
        p1_damage -= random.randint(defend_points-5, defend_points+5)

    if p2_choice == "A" or p2_choice == "a":
        p1_damage += random.randint(attack_damage-5, attack_damage+5)
    elif p2_choice == "H" or p2_choice == "h":
        p2_health += random.randint(heal_restore-5, heal_restore+5)
    elif p2_choice == "D" or p2_choice == "d":
        p2_damage -= random.randint(defend_points-5, defend_points+5)

    if p1_damage < 0:
        p1_damage = 0
    if p2_damage < 0:
        p2_damage = 0


    p1_health -= p1_damage
    p2_health -= p2_damage

    print("Player 1 receives damage:", p1_damage)
    print("Player 2 receives damage:", p2_damage)
    print("Player 1 health:", p1_health)
    print("Player 2 health:", p2_health)
    turn += 1

if p1_health > 0:
    print("Player 1 wins")
if p2_health > 0:
    print("Player 2 wins")