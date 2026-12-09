def part1(input_map):
    count = 0
    for l in range(len(input_map)):
        line = input_map[l].strip()
        p1 = 0
        p2 = 1
        while p1 < len(line) - 1:
            if line[p1] != "#":
                p1 += 1
                p2 = p1 + 1
                continue
            while p2 < len(line):
                if line[p2] != "#":
                    p2 += 1
                    continue
                diff = p2 - p1
                l2 = l + diff
                if l2 >= len(input_map):
                    p2 += 1
                    continue
                if input_map[l2][p1] == "#" and input_map[l2][p2] == "#":
                    count += 1
                p2 += 1
            p1 += 1
            p2 = p1 + 1
    return count


if __name__ == "__main__":
    with open("Day3/data.txt") as f:
        input_map = f.readlines()

    part1_res = part1(input_map)
    print(f"Day 3 part 1 answer: {part1_res}")
