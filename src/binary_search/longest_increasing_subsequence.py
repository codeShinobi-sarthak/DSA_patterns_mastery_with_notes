#! link : https://leetcode.com/problems/longest-increasing-subsequence/?envType=study-plan-v2&envId=binary-search

# note:  can also be solved as DP


def length_of_lis(nums: list[int]) -> int:
    # List to store the smallest tail of all increasing subsequences
    tails: list[int] = []

    for num in nums:
        # Perform binary search on tails to find the insertion index
        # (the standard library's bisect.bisect_left(tails, num) does exactly this)
        left, right = 0, len(tails)

        while left < right:
            mid = left + (right - left) // 2

            if tails[mid] < num:
                left = mid + 1  # num is bigger, move right
            else:
                right = mid  # num could be placed here or earlier

        # If left == len(tails), it means num is greater than all elements → extend sequence
        if left < len(tails):
            tails[left] = num  # Replace to maintain the smallest possible tail
        else:
            tails.append(num)  # Append new subsequence

    # Length of tails = length of LIS
    return len(tails)


if __name__ == "__main__":
    print(length_of_lis([0, 1, 0, 3, 2, 3]))
