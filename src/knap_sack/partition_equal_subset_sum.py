#! link: https://leetcode.com/problems/partition-equal-subset-sum/?envType=daily-question&envId=2025-04-07


def can_partition(nums: list[int]) -> bool:
    total = sum(nums)
    if total % 2 != 0:
        return False

    target = total // 2
    dp = [False] * (target + 1)
    dp[0] = True

    for num in nums:
        for j in range(target, num - 1, -1):
            dp[j] = dp[j] or dp[j - num]

    return dp[target]


if __name__ == "__main__":
    print(can_partition([1, 5, 11, 5]))
