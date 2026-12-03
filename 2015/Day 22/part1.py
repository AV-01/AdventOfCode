import heapq
lines = open('input.txt').read().split('\n')
# --- INPUTS ---
BOSS_HP = int(lines[0].split(": ")[1])      # Replace with your puzzle input
BOSS_DAMAGE = int(lines[1].split(": ")[1])   # Replace with your puzzle input
HARD_MODE = False  # Set False for Part 1, True for Part 2

# Spells: (Cost, Name) - Logic handled in loop
SPELLS = [
    (53, 'Missile'),
    (73, 'Drain'),
    (113, 'Shield'),
    (173, 'Poison'),
    (229, 'Recharge')
]

def solve():
    # State: (Mana_Spent, P_HP, P_Mana, B_HP, Shield_Timer, Poison_Timer, Recharge_Timer)
    # Priority Queue sorts by first element (Mana_Spent)
    queue = [(0, 50, 500, BOSS_HP, 0, 0, 0)]
    seen = set()

    min_mana = float('inf')

    while queue:
        cost, p_hp, p_mana, b_hp, s_time, p_time, r_time = heapq.heappop(queue)

        # Optimization: Don't explore if we already found a cheaper win (though Dijkstra usually finds cheapest first)
        if cost >= min_mana:
            continue

        # Optimization: avoid redundant states
        state = (p_hp, p_mana, b_hp, s_time, p_time, r_time)
        if state in seen: continue
        seen.add(state)

        # --- PLAYER TURN ---

        # Hard Mode penalty
        if HARD_MODE:
            p_hp -= 1
            if p_hp <= 0: continue

        # Apply Effects (Start of Player Turn)
        p_armor = 0
        if s_time > 0:
            p_armor = 7
            s_time -= 1
        if p_time > 0:
            b_hp -= 3
            p_time -= 1
        if r_time > 0:
            p_mana += 101
            r_time -= 1

        # Check Boss Death after effects
        if b_hp <= 0:
            min_mana = min(min_mana, cost)
            continue

        # Try casting each spell
        for spell_cost, spell_name in SPELLS:
            if spell_cost > p_mana: continue # Can't afford

            # Create new state variables for this branch
            new_p_hp = p_hp
            new_p_mana = p_mana - spell_cost
            new_b_hp = b_hp
            new_s_time = s_time
            new_p_time = p_time
            new_r_time = r_time
            new_cost = cost + spell_cost

            # Spell Logic & Restriction Check
            if spell_name == 'Missile':
                new_b_hp -= 4
            elif spell_name == 'Drain':
                new_b_hp -= 2
                new_p_hp += 2
            elif spell_name == 'Shield':
                if new_s_time > 0: continue # Already active
                new_s_time = 6
            elif spell_name == 'Poison':
                if new_p_time > 0: continue # Already active
                new_p_time = 6
            elif spell_name == 'Recharge':
                if new_r_time > 0: continue # Already active
                new_r_time = 5

            # Check Boss Death after spell
            if new_b_hp <= 0:
                min_mana = min(min_mana, new_cost)
                continue

            # --- BOSS TURN ---

            # Apply Effects (Start of Boss Turn)
            b_armor = 0
            if new_s_time > 0:
                b_armor = 7 # Effect is active for defense calculation
                new_s_time -= 1
            if new_p_time > 0:
                new_b_hp -= 3
                new_p_time -= 1
            if new_r_time > 0:
                new_p_mana += 101
                new_r_time -= 1

            # Check Boss Death after effects
            if new_b_hp <= 0:
                min_mana = min(min_mana, new_cost)
                continue

            # Boss Attack
            dmg = max(1, BOSS_DAMAGE - b_armor)
            new_p_hp -= dmg

            if new_p_hp > 0:
                heapq.heappush(queue, (new_cost, new_p_hp, new_p_mana, new_b_hp, new_s_time, new_p_time, new_r_time))

    return min_mana

print(solve())