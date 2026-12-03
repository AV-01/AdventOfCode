import math

num = int(open('input.txt').read().strip())
bottom_bound = int(math.floor(math.sqrt(num))**2)
top_bound = int(math.ceil(math.sqrt(num))**2)

def solution(target: int) -> int:
    if target <= 1:
        return 0

    # Find the odd perfect square >= target
    root = math.ceil(math.sqrt(target))
    if root % 2 == 0:
        root += 1

    # Determine which ring you are on
    ring = (root - 1) // 2

    # Calculate the numbers at the centers of the 4 sides on this ring
    side_length = 2 * ring
    bottom_right = root ** 2
    centers = [bottom_right - (side_length // 2) - (i * side_length) for i in range(4)]

    # Manhattan distance = steps inward (ring) + steps to the closest side center
    return ring + min(abs(target - c) for c in centers)


print(solution(num))