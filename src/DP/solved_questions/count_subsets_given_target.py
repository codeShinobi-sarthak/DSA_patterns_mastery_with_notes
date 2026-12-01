"""
Given an array arr[] of length n and an integer target, the task is to
find the number of subsets with a sum equal to target.

Examples:

    Input: arr[] = [1, 2, 3, 3], target = 6
    Output: 3
    Explanation: All the possible subsets are [1, 2, 3], [1, 2, 3] and [3, 3]

    Input: arr[] = [1, 1, 1, 1], target = 1
    Output: 4
    Explanation: All the possible subsets are [1], [1], [1] and [1]
"""


def count_subsets_given_target(nums: list[int], target: int) -> int:
    return _backtrack(nums, target, 0)


def _backtrack(nums: list[int], remaining: int, index: int) -> int:
    if remaining == 0:
        return 1
    if index == len(nums) or remaining < 0:
        return 0

    # Include current element
    include = _backtrack(nums, remaining - nums[index], index + 1)

    # Exclude current element
    exclude = _backtrack(nums, remaining, index + 1)

    return include + exclude


# Alternative 1: carry the current sum forward
#
# def _backtrack(nums, target, index, curr_sum):
#     # ✅ Base Case: Found valid subset
#     if curr_sum == target:
#         return 1
#
#     # ❌ Base Case: Out of bounds or sum exceeded
#     if index == len(nums) or curr_sum > target:
#         return 0
#
#     # 🎯 Choices: include or exclude the current element
#     include = _backtrack(nums, target, index + 1, curr_sum + nums[index])
#     exclude = _backtrack(nums, target, index + 1, curr_sum)
#
#     return include + exclude


# Alternative 2: global counter
#
# count = 0  # ✅ Global count
#
# def _backtrack(nums, target, index, curr_sum):
#     global count
#     if curr_sum == target:
#         count += 1
#         # ❗ Don't return — we may find other subsets further ahead
#
#     if index == len(nums) or curr_sum > target:
#         return
#
#     for i in range(index, len(nums)):
#         _backtrack(nums, target, i + 1, curr_sum + nums[i])  # ✅ move forward


if __name__ == "__main__":
    print(count_subsets_given_target([1, 2, 3, 3], 6))
