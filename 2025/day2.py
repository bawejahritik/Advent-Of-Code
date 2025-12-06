ranges = []

with open("2025/day2/input.txt", "r") as f:
    inputs = f.readline()
    for line in inputs.split(","):
        ranges.append(line.rstrip("\n"))


def check_if_id_is_valid(id: str):
    mid = (len(id) // 2) + 1

    for i in range(1, mid):
        parts = set()
        for j in range(0, len(id), i):
            parts.add(id[j : j + i])
        if len(parts) == 1:
            return True

    return False


result = 0

for input in ranges:
    start, end = input.split("-")

    for current_id in range(int(start), int(end) + 1):
        if check_if_id_is_valid(str(current_id)):
            result += current_id

print("Result -> ", result)
