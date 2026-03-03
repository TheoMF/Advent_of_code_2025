class GridManager:
    """Class That manage a roll paper grid."""

    def __init__(self, grid: list[list[int]]) -> None:
        """Initialize the class with a roll paper grid."""
        self.grid = grid
        self.nb_rows = len(grid)
        self.nb_cols = len(grid[0])

    def get_adjacents_coords_list(self, row_idx: int, col_idx: int) -> list[list[int]]:
        """Return every valid adjacents coordinates to the given coordinates."""
        adjacents_coords_list = []
        for row_shift in range(-1, 2):
            for col_shift in range(-1, 2):
                adj_row_idx = row_idx + row_shift
                adj_col_idx = col_idx + col_shift

                # Test if coordinates are valid.
                if adj_row_idx == row_idx and adj_col_idx == col_idx:
                    continue
                if (
                    adj_row_idx < 0
                    or adj_row_idx >= self.nb_rows
                    or adj_col_idx < 0
                    or adj_col_idx >= self.nb_cols
                ):
                    continue

                adjacents_coords_list.append([adj_row_idx, adj_col_idx])
        return adjacents_coords_list

    def paper_roll_is_accessible_at_coords(self, row_idx: int, col_idx: int) -> bool:
        """Return True if coordinate has a paper roll that is accessible."""
        # Ensure there's a paper roll at the given coordinates.
        if self.grid[row_idx][col_idx] != "@":
            return False

        # Calculte how many adjacents coordinates also has a paper roll.
        nb_adjacents_paper_rolls = 0
        adjacents_coords_list = self.get_adjacents_coords_list(row_idx, col_idx)
        for adjacents_coords in adjacents_coords_list:
            if self.grid[adjacents_coords[0]][adjacents_coords[1]] == "@":
                nb_adjacents_paper_rolls += 1

        if nb_adjacents_paper_rolls < 4:
            return True
        return False

    def remove_roll_paper_at_coords(self, row_idx: int, col_idx: int) -> None:
        """Remove roll paper at coordinates."""
        self.grid[row_idx][col_idx] = "x"


if __name__ == "__main__":
    # Read Grid.
    with open("input_data.txt", "r") as f:
        grid = f.read().splitlines()

        # Convert grid line string to list of characters
        for idx, grid_line in enumerate(grid):
            grid[idx] = [value for value in grid_line]

    # Initialize variables.
    grid_manager = GridManager(grid)
    result_part1 = 0
    result_part2 = 0

    # Compute Part 1 of the puzzle result.
    for row_idx in range(grid_manager.nb_rows):
        for col_idx in range(grid_manager.nb_cols):
            if grid_manager.paper_roll_is_accessible_at_coords(row_idx, col_idx):
                result_part1 += 1

    # Compute Part 2 of the puzzle result.
    while 1:
        found_rolls_to_remove = False
        for row_idx in range(grid_manager.nb_rows):
            for col_idx in range(grid_manager.nb_cols):
                if grid_manager.paper_roll_is_accessible_at_coords(row_idx, col_idx):
                    result_part2 += 1
                    grid_manager.remove_roll_paper_at_coords(row_idx, col_idx)
                    found_rolls_to_remove = True
        if not found_rolls_to_remove:
            break

    print("result part1 ", result_part1)  # 1397
    print("result part2 ", result_part2)  # 8758
