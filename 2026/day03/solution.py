from pathlib import Path

BASE_DIR = Path(__file__).parent


def parse(data: str):
    return data.strip().splitlines()

def square_count (x:int, y:int, map):
    map_len = len(map)
    map_width = len(map[0]) if map and map[0] else None
    total = 0
    if not map_width or not map_len or x >= map_width or y >= map_len:
        return 0

    if map[y][x] != '#':
        return total

    # for every tree in row check if it makes a square
    for i in range(x+1, map_width):
        if map[y][i] == '#':
            side = i - x
            lower_y = y + side
            if (lower_y >= map_len):
                continue
            if map[lower_y][x] == '#' and map[lower_y][i] == '#':
                total += 1

    return total
    
def part1(data):
    forest_map = []
    for row in data:
        forest_map.append(list(row))

    total = 0
    for r, row in enumerate(forest_map):
        for c, item in enumerate(row):
            total += square_count(c, r, forest_map)
    return total


def tree_coords (data):
    coords = []
    for r, row in enumerate(data):
        for c, item in enumerate(row):
            if item == '#':
                coords.append(tuple([r,c]))
    return coords

def part2(data):
    coords = tree_coords(data)
    total = 0

    # Compare every coord to every other to see if its a side to a square
    for coord in coords:
        for other_coord in coords:
            if coord == other_coord:
                continue

            delta = [coord[0] - other_coord[0], coord[1] - other_coord[1]]

            # Check if we have the other two corners in our coords
            c3 = tuple([other_coord[0] + delta[1], other_coord[1] - delta[0]])
            c4 = tuple([coord[0] + delta[1], coord[1] - delta[0]])

            if c3 in coords and c4 in coords:
                total += 1

    # Because we check each side we need to divide by 4
    # todo Figure out how to prevent finding all 4 sides to speed up
    return total / 4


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