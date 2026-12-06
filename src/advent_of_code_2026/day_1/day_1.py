from math import prod
from pathlib import Path
from typing import Counter

from advent_of_code_2026.utils.utils import get_input_data, get_logger

logger = get_logger()


input_data = get_input_data(Path(__file__).resolve().parent / "input.txt")

logger.info("***** Day 1 *****")

item_counts = Counter(int(line) for line in input_data)
top_three = item_counts.most_common(3)

logger.info(f"Part 1: {prod(item_id for item_id, _ in top_three)}")

bottom_three = item_counts.most_common()[:-4:-1]

logger.info(f"Part 2: {prod(item_id for item_id, _ in bottom_three)}")
