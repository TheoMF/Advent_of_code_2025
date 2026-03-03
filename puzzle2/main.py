def id_is_repeated_pattern(str_id: str, pattern_size: int) -> bool:
    """Return True if the id is a repeated pattern with given size, False otherwise."""
    # if id is one digit, or the number of digits isn't a multiple of the pattern size, return False.
    if len(str_id) == 1 or len(str_id) % pattern_size != 0:
        return False

    # Calculate how many times the patterns would appear and test each of them.
    nb_pattern_to_test = len(str_id) // pattern_size
    for pattern_idx in range(1, nb_pattern_to_test):
        if (
            str_id[:pattern_size]
            != str_id[(pattern_idx) * pattern_size : ((pattern_idx + 1) * pattern_size)]
        ):
            return False
    return True


if __name__ == "__main__":
    # Initialize variables.
    with open("input_data.txt", "r") as f:
        ids_ranges = f.read().split(",")
    result_part1 = 0
    result_part2 = 0

    for ids_range in ids_ranges:
        ids_range_list = ids_range.split("-")
        for id in range(int(ids_range_list[0]), int(ids_range_list[1])):
            str_id = str(id)

            # Update first number of the puzzle.
            if id_is_repeated_pattern(str_id, len(str_id) // 2):
                result_part1 += id

            # Update second number of the puzzle.
            for pattern_size in range(1, len(str_id) // 2 + 1):
                if id_is_repeated_pattern(str_id, pattern_size):
                    result_part2 += id
                    break

    print("result part1 ", result_part1)  # 13108371860
    print("result part2 ", result_part2)  # 22471660255
