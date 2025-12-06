def part1(banks):
    result = 0
    for bank in banks:
        left_max = int(bank[0])
        max_joltage = 0

        for i in range(1, len(bank)):
            right = int(bank[i])
            current_joltage = (left_max * 10) + right
            max_joltage = max(current_joltage, max_joltage)
            left_max = max(right, left_max)

        result += max_joltage

    return result


def part2(banks):
    result = 0

    for bank in banks:
        max_joltage = 0
        running_max = -1
        running_max_pos = -1
        window_size = 12

        i = 0
        while i < len(bank):
            current_window = bank[i : len(bank) - window_size + 1]
            for pos, j in enumerate(current_window):
                if int(j) > running_max:
                    running_max = int(j)
                    running_max_pos = pos

            i = i + running_max_pos + 1
            window_size -= 1
            if window_size < 0:
                break
            max_joltage = (max_joltage * 10) + running_max
            running_max = -1

        result += max_joltage

    return result


if __name__ == "__main__":
    banks = []
    with open("input.txt", "r") as f:
        inputs = f.readlines()
        for line in inputs:
            banks.append(line.rstrip("\n"))

    print("Part 1 Result -> ", part1(banks))
    print("Part 2 Result -> ", part2(banks))
