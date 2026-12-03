boss_data = {x.split(": ")[0]: int(x.split(": ")[1]) for x in open('input.txt').read().split("\n")}
PLAYER_HP = 100
player_shop = """
Weapons:    Cost  Damage  Armor
Dagger        8     4       0
Shortsword   10     5       0
Warhammer    25     6       0
Longsword    40     7       0
Greataxe     74     8       0

Armor:      Cost  Damage  Armor
Leather      13     0       1
Chainmail    31     0       2
Splintmail   53     0       3
Bandedmail   75     0       4
Platemail   102     0       5

Rings:      Cost  Damage  Armor
Damage +1    25     1       0
Damage +2    50     2       0
Damage +3   100     3       0
Defense +1   20     0       1
Defense +2   40     0       2
Defense +3   80     0       3
""".strip().split("\n")

weapons = [w.split() for w in player_shop[1:6]]
# [weapon name, cost, damage, armor]
armor = [w.split() for w in player_shop[8:13]]
armor.append(['no armor', 0, 0, 0])
# [armor name, cost, damage, armor]
rings = [w.split() for w in player_shop[15:]]
# [ring name, +num, cost, damage, armor]
import itertools
import math

# T = 0
cheapest = float('inf')
for w in weapons:
    for a in armor:
        for i in range(0, 3):  # iterate offer combos or 0,1 or 2 rings
            for r in itertools.combinations(rings, r=i):
                player_attack = int(w[2])
                player_defense = int(a[3])
                cost = int(w[1]) + int(a[1])
                for r_stats in r:
                    player_attack += int(r_stats[3])
                    player_defense += int(r_stats[4])
                    cost += int(r_stats[2])
                try:
                    moves_for_player_to_win = min(boss_data['Hit Points'], math.ceil(boss_data['Hit Points']/(player_attack - boss_data['Armor'])))
                except ZeroDivisionError:
                    moves_for_boss_to_win = boss_data['Hit Points']
                try:
                    moves_for_boss_to_win = min(PLAYER_HP, math.ceil(PLAYER_HP/(boss_data['Damage'] - player_defense)))
                except ZeroDivisionError:
                    moves_for_boss_to_win = PLAYER_HP
                # print(moves_for_boss_to_win, moves_for_player_to_win)
                if moves_for_player_to_win <= moves_for_boss_to_win:
                    cheapest = min(cheapest, cost)

print(cheapest)
