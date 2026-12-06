from pathlib import Path

from advent_of_code_2026.utils.utils import get_input_data, get_logger

logger = get_logger()


input_data = get_input_data(Path(__file__).resolve().parent / "input.txt")

logger.info(input_data)
