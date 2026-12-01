#! link: https://leetcode.com/problems/palindrome-partitioning/


def partition(s: str) -> list[list[str]]:
    result: list[list[str]] = []
    current: list[str] = []
    _backtrack(s, 0, current, result)
    return result


def _backtrack(s: str, start: int, current: list[str], result: list[list[str]]) -> None:
    if start == len(s):
        result.append(current.copy())
        return

    for end in range(start + 1, len(s) + 1):
        sub_str = s[start:end]
        if _is_palindrome(sub_str):
            current.append(sub_str)
            _backtrack(s, start + 1, current, result)
            current.pop()


def _is_palindrome(text: str) -> bool:
    if len(text) == 1:
        return True
    left, right = 0, len(text) - 1
    while left < right:
        if text[left] != text[right]:
            return False
        left += 1
        right -= 1
    return True
