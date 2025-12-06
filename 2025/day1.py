instructions = []

with open("2025/day1/input.txt", "r") as f:
    inputs = f.readlines()
    for line in inputs:
        instructions.append(line.rstrip("\n"))


result = 0
current_dial_position = 50
dial_positions = [i for i in range(0, 100)]

for instruction in instructions:
    direction = instruction[0]
    steps = int(instruction[1:])

    if direction == "L":
        step = -1
    else:
        step = 1

    for _ in range(steps):
        current_dial_position = (current_dial_position + step) % 100
        if current_dial_position == 0:
            result += 1

print("Result -> ", result)
