from math import prod
from pathlib import Path
from typing import Counter

from advent_of_code_2026.utils.utils import parse

INPUT_FILE = Path(__file__).resolve().parent / "input" / "input.txt"


with open(INPUT_FILE) as file:
    input_data = parse(file.read())

item_counts = Counter(int(line) for line in input_data)

# print(item_counts)

top_three = item_counts.most_common(3)

# print(top_three)
print(f"Day 1 Part 1: {prod(item_id for item_id, _ in top_three)}")
