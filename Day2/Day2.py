WAYPOINTS = "roygbv"
REORDERED_WAYPOINTS = "rvbgyo"
def part1(program):
    p = 0
    total = 0
    for c in program:
        if (c == WAYPOINTS[p]):
            p += 1
            total += 1
            if (p >= len(WAYPOINTS)):
                p = 0
        while(c != WAYPOINTS[p]):
            p += 1
            total += 1
            if (p >= len(WAYPOINTS)):
                p = 0
    return total

def part2(program):
    points = set(program)
    max_loss = 0
    for c in points:
        if REORDERED_WAYPOINTS.index(c) > max_loss:
            max_loss = REORDERED_WAYPOINTS.index(c)
    res = (len(program)* 6) - max_loss
    return res
        

if __name__ == "__main__":
    with open(r"Day2/data.txt","r") as file:
        program = file.read().strip()
        part1_res = part1(program)
        print(f"Day 2 part 1 answer: {part1_res}")
        part2_res = part2(program)
        print(f"Day 2 part 2 answer: {part2_res}")