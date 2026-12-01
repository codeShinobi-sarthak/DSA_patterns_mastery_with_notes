#! Question Link : https://leetcode.com/problems/3sum/
#! Solution Link (Explained) : https://leetcode.com/problems/3sum/solutions/6567156/triple-trouble-finding-three-sum-zeros-like-a-pro-simplified/


def three_sum(nums: list[int]) -> list[list[int]]:
    ans = []
    nums.sort()  # Sort the array

    for i in range(len(nums) - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue

        if nums[i] > 0:
            break

        left = i + 1
        right = len(nums) - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if total == 0:
                ans.append([nums[i], nums[left], nums[right]])
                while left < right and nums[left] == nums[left + 1]:
                    left += 1

                while left < right and nums[right] == nums[right - 1]:
                    right -= 1
                left += 1
                right -= 1
            elif total < 0:
                left += 1
            else:
                right -= 1

    return ans


if __name__ == "__main__":
    pass
