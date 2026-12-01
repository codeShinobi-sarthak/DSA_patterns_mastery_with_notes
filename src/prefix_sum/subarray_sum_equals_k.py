#! Link: https://leetcode.com/problems/subarray-sum-equals-k/description/

from collections import defaultdict


def subarray_sum(nums: list[int], k: int) -> int:
    seen: defaultdict[int, int] = defaultdict(int)
    seen[0] = 1  # Important base case

    count = 0
    prefix_sum = 0

    for num in nums:
        prefix_sum += num

        need = prefix_sum - k
        if need in seen:
            count += seen[need]

        seen[prefix_sum] += 1

    return count
