#! link:


def subsets_with_dup(nums: list[int]) -> list[list[int]]:
    subsets: list[list[int]] = []
    nums.sort()  # 🔑 Step 1: Sort to handle duplicates
    _backtrack(nums, 0, [], subsets)
    return subsets


def _backtrack(nums: list[int], start: int, current: list[int], subsets: list[list[int]]) -> None:
    subsets.append(current.copy())  # ✅ Add subset at each recursion

    for i in range(start, len(nums)):
        # 🔁 Skip duplicates
        if i > start and nums[i] == nums[i - 1]:
            continue

        current.append(nums[i])
        _backtrack(nums, i + 1, current, subsets)  # Recurse
        current.pop()  # Backtrack
