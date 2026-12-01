from collections import defaultdict
def part1(input):
    freq = defaultdict(int)
    for id in input:
        freq[int(id)] += 1
    sorted_freq = list(sorted(freq.items(), key= lambda item: item[1],reverse=True))
    answer = sorted_freq[0][0] * sorted_freq[1][0] * sorted_freq[2][0]
    return answer

if __name__ == "__main__":
    with open(r"Day1/data.txt","r") as file:
        lines = file.read().splitlines()
        res = part1(lines)
        print(f"Day 1 part 1 answer: {res}")
