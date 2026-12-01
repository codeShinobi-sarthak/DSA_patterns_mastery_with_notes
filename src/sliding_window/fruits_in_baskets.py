#! Link : https://leetcode.com/problems/fruit-into-baskets/

from collections import defaultdict


def total_fruit(fruits: list[int]) -> int:
    max_fruits = 0
    left = 0
    type_to_count: defaultdict[int, int] = defaultdict(int)

    for right, curr_fruit in enumerate(fruits):
        type_to_count[curr_fruit] += 1

        if len(type_to_count) > 2:
            left_fruit = fruits[left]

            type_to_count[left_fruit] -= 1
            if type_to_count[left_fruit] == 0:
                del type_to_count[left_fruit]
            left += 1

        max_fruits = max(max_fruits, right - left + 1)

    return max_fruits


#    more optimised aproach


def total_fruit_2(fruits: list[int]) -> int:
    fruit1, fruit2 = fruits[0], -1  # Two types of fruits allowed
    left, prev_fruit_index = 0, 0  # Left pointer and last occurrence of fruit1
    max_fruits = 0

    for right in range(1, len(fruits)):
        curr_fruit = fruits[right]

        if curr_fruit != fruit1:
            # If we encounter a third fruit type
            if curr_fruit != fruit2 and fruit2 != -1:
                max_fruits = max(max_fruits, right - left)
                left = prev_fruit_index  # Move left to previous fruit's start

            # Update fruit types
            fruit2 = fruit1
            fruit1 = curr_fruit
            prev_fruit_index = right  # Mark start of the new fruit sequence

    return max(max_fruits, len(fruits) - left)


if __name__ == "__main__":
    fruits = [1, 1, 2, 2, 0, 0, 0]
    print(total_fruit(fruits))  # Expected output: 4
