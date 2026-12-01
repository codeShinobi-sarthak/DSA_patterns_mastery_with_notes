def sum_subarray_mins(arr: list[int]) -> int:
    MOD = 1_000_000_007
    n = len(arr)
    stack: list[int] = []  # indices
    total = 0

    for i in range(n + 1):
        while stack and (i == n or arr[stack[-1]] > arr[i]):
            idx = stack.pop()
            left = stack[-1] if stack else -1
            left_count = idx - left
            right_count = i - idx
            total = (total + arr[idx] * left_count * right_count) % MOD
        stack.append(i)

    return total
