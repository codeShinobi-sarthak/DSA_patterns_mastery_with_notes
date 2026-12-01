"""
❓ Question: Partitions with Given Difference

Given an array arr[], partition it into two subsets (possibly empty)
such that each element belongs to only one subset.

Let the sum of elements of the two subsets be sum1 and sum2.
Given a difference `d`, count the number of ways to partition the array
such that:

➤ sum1 >= sum2
➤ sum1 - sum2 = d

📥 Input:  arr[] (array of integers), d (required difference)
🎯 Output: Number of valid partitions satisfying the above conditions.

Example:
arr = [1, 1, 2, 3], d = 1
Output = 3
Explanation: The valid partitions are:
  [1, 3] and [1, 2] -> 4 - 3 = 1
  [1, 2] and [1, 3] -> 3 - 2 = 1
  [3, 1] and [1, 2] -> 4 - 3 = 1

🎓 Concept: This is a variation of the subset sum problem and is solved
using dynamic programming.
"""


# 🧠 DP-based solution
def count_partitions_with_diff(arr: list[int], d: int) -> int:
    total_sum = sum(arr)

    # Handle invalid cases
    if (total_sum + d) % 2 != 0:
        return 0

    target = (total_sum + d) // 2

    return _count_subsets_with_sum(arr, target)


# 🎯 Count subsets with a given sum (classic subset sum DP)
def _count_subsets_with_sum(arr: list[int], target: int) -> int:
    return 0


# if __name__ == "__main__":
#     arr = [1, 1, 2, 3]
#     d = 1
#     print("Total partitions:", count_partitions_with_diff(arr, d))
