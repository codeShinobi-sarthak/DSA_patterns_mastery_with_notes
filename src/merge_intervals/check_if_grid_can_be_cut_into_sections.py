def check_valid_cuts(n: int, rectangles: list[list[int]]) -> bool:
    # Try both horizontal and vertical cuts
    return _check_cuts(rectangles, 0) or _check_cuts(rectangles, 1)


# Check if valid cuts can be made in a specific dimension
def _check_cuts(rectangles: list[list[int]], index: int) -> bool:
    sections = 0

    # Sort rectangles by their starting coordinate in the given points
    rectangles.sort(key=lambda rect: rect[index])

    # Track the furthest ending coordinate seen so far
    furthest = rectangles[0][index + 2]

    for rectangle in rectangles[1:]:
        # If current rectangle starts after the furthest end we've seen,
        # we found a gap where a cut can be made
        if furthest <= rectangle[index]:
            sections += 1

        # Update the furthest ending coordinate
        furthest = max(furthest, rectangle[index + 2])

    # We need at least 2 gaps to create 3 sections
    return sections >= 2


if __name__ == "__main__":
    n = 5
    rectangles = [[0, 0, 2, 2], [2, 0, 4, 2], [4, 0, 5, 5]]
    print(check_valid_cuts(n, rectangles))
