from collections import defaultdict
def build_id_frequency_map(input):
    freq = defaultdict(int)
    for id in input:
        freq[int(id)] += 1
    return freq


def part1(freq):
    sorted_freq = sorted(freq.items(), key= lambda item: item[1],reverse=True)
    answer = sorted_freq[0][0] * sorted_freq[1][0] * sorted_freq[2][0]
    return answer

def part2(freq):
    sorted_freq = sorted(freq.items(), key= lambda item: item[1])
    answer = sorted_freq[0][0] * sorted_freq[1][0] * sorted_freq[2][0]
    return answer

if __name__ == "__main__":
    with open(r"Day1/data.txt","r") as file:
        ids = file.read().splitlines()
        freq_map = build_id_frequency_map(ids)
        part_1_res = part1(freq_map)
        print(f"Day 1 part 1 answer: {part_1_res}")
        part_2_res = part2(freq_map)
        print(f"Day 1 part 2 answer: {part_2_res}")

