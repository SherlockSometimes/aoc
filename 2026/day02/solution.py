from pathlib import Path
from collections import Counter
import sys

BASE_DIR = Path(__file__).parent

main_pattern = list("roygbv")
pattern_len = len(main_pattern)

def parse(data: str):
    return data.strip().splitlines()

def find_distance(start: str, end: str, pattern:str) -> int:
    """Return the distance from start to end in pattern,
       wrapping around if needed.
    """

    # Find the start char
    start_idx = pattern.index(start)
    
    # Find the end char starting from start
    if end in pattern[start_idx + 1:]:
        end_idx = pattern.index(end, start_idx)
    else:
        # Wrap if not found
        end_idx = pattern.index(end) + len(pattern)
        
    return end_idx - start_idx

def part1(data):
    exec_program = data[0]
    pos = 0
    prev_let = "r"
    for letter in exec_program:
        pos += find_distance(prev_let, letter, main_pattern)
        prev_let = letter
    return pos

def part2(data):
    counts = Counter(data[0])
    letters_left = main_pattern.copy()
    letter = letters_left[0]
    prev_let = letter
    total = 0

    while letters_left:
        count = counts[letter]
        if count > 0:
            # Add distance to the first occurrence, then 6 for each repeat
            total += find_distance(prev_let, letter, main_pattern)
            total += (count - 1) * 6
            prev_let = letter

        # Remove current letter and pick the next from the end of the list
        letters_left.remove(letter)
        if letters_left:
            letter = letters_left[-1]

    return total

if __name__ == "__main__":
    sample_file = BASE_DIR / "sample.txt"
    input_file = BASE_DIR / "input.txt"

    if sample_file.exists() and sample_file.stat().st_size > 0:
        sample_data = parse(sample_file.read_text(encoding="utf-8"))
        print("Sample Part 1:", part1(sample_data))
        print("Sample Part 2:", part2([sample_data[1]]))

    if input_file.exists() and input_file.stat().st_size > 0:
        real_data = parse(input_file.read_text(encoding="utf-8"))
        print("Part 1:", part1(real_data))
        print("Part 2:", part2(real_data))