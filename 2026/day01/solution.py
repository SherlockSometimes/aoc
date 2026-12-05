from pathlib import Path
from collections import Counter

BASE_DIR = Path(__file__).parent


def parse(data: str):
    return data.strip().splitlines()

def times (items:list[str]):
    total = 1
    for num in items:
        total *= int(num)
    return total

def part1(data):
    sorted_counts = Counter(data).most_common()
    if len(sorted_counts) > 2:
        return times([item[0] for item in sorted_counts[:3]])
    return "err"


def part2(data):
    sorted_counts = Counter(data).most_common()
    if len(sorted_counts) > 2:
        return times([item[0] for item in sorted_counts[-3:]])
    return "err"
    pass


if __name__ == "__main__":
    sample_file = BASE_DIR / "sample.txt"
    input_file = BASE_DIR / "input.txt"

    if sample_file.exists() and sample_file.stat().st_size > 0:
        sample_data = parse(sample_file.read_text(encoding="utf-8"))
        print("Sample Part 1:", part1(sample_data))
        print("Sample Part 2:", part2(sample_data))

    if input_file.exists() and input_file.stat().st_size > 0:
        real_data = parse(input_file.read_text(encoding="utf-8"))
        print("Part 1:", part1(real_data))
        print("Part 2:", part2(real_data))