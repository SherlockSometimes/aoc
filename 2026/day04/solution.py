from collections import Counter
from pathlib import Path

BASE_DIR = Path(__file__).parent


def parse(data: str):
    return data.strip().splitlines()

def check_pattern(pattern, line):
    idx = 0
    pattern_len = len(pattern)

    for color in line:
        p_char = pattern[idx]
        if p_char == color or p_char == '?' or color == '?':
            # Replace wildcard with first instance
            if p_char == '?' and color != '?':
                pattern = pattern[:idx] + color + pattern[idx + 1:]
            # reset idx if we go past len
            idx = (idx + 1) % pattern_len
        else:
            return False

    return True


def find_pattern_min(line):
    # 1 color or all wildcards
    if len(set(line.replace('?', ''))) <= 1:
        return 1

    pattern = ''
    for color in line:
        pattern += color
        if check_pattern(pattern, line):
            return len(pattern)

    return None

def part1(data):
    total = 0
    for line in data:
            total += find_pattern_min (line.strip())
    return total


def part2(data):
    return find_pattern_min ("".join(data))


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