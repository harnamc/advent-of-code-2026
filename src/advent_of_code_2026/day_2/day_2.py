from pathlib import Path

from advent_of_code_2026.utils.utils import get_input_data, get_logger

logger = get_logger()

ROAD: str = "roygbv"

input_data: str = get_input_data(Path(__file__).resolve().parent / "input.txt")[0]
current_position = 0
total_number_of_steps = 0

for target_letter in input_data:
    target_position = ROAD.index(target_letter)
    total_number_of_steps += (target_position - current_position) % 6 or 6
    current_position = target_position

logger.info(f"Part 1: {total_number_of_steps}")
