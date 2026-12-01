#! Link : https://leetcode.com/problems/next-greater-element-i/


def next_greater_element(nums1: list[int], nums2: list[int]) -> list[int]:
    next_greater: dict[int, int] = {}  # stores -> (element, next greater element)
    stack: list[int] = []  # a Python list works as a stack

    for num in reversed(nums2):
        while stack and stack[-1] < num:
            stack.pop()
        next_greater[num] = stack[-1] if stack else -1
        stack.append(num)

    return [next_greater[num] for num in nums1]
