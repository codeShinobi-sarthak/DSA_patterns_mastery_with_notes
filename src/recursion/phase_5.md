## ⭐ Template 1: **Subsequence Pattern**

> Used when you need to include/exclude elements — classic recursion intro!

### 🧩 Core Structure:
```python
def solve(index: int, current: list[int], arr: list[int]) -> None:
    if index == len(arr):
        print(current)
        return

    # Pick the element
    current.append(arr[index])
    solve(index + 1, current, arr)

    # Backtrack
    current.pop()

    # Do NOT pick the element
    solve(index + 1, current, arr)
```

### 🔥 Used In:
- All Subsequences
- Subset Sums
- Count number of subsequences with sum `k`
- Can be converted into DP with memoization later

---

## ⭐ Template 2: **Pick / Not Pick with Return Type (Functional Style)**

> Return-type version of subsequence for problems like:
> “Return all subsequences with sum X”, “Return subsets of a string”, etc.

### 🧩 Core Structure:
```python
def solve(index: int, arr: list[int], current: list[int]) -> list[list[int]]:
    if index == len(arr):
        return [current.copy()]

    # Pick
    current.append(arr[index])
    left = solve(index + 1, arr, current)
    current.pop()

    # Not Pick
    right = solve(index + 1, arr, current)

    return left + right  # Merge results
```

### 🔥 Used In:
- Return all subsequences
- Power set
- Count/print/return variants
- Palindromic partitions (modified)

---

## ⭐ Template 3: **Tree Recursion (Backtracking Style)**

> The ultimate recursive tool: Used in permutations, N-Queens, Sudoku, etc.

### 🧩 Core Structure:
```python
def solve(current: list[int], used: list[bool], nums: list[int]) -> None:
    if len(current) == len(nums):
        print(current)
        return

    for i in range(len(nums)):
        if used[i]:
            continue

        # Choose
        current.append(nums[i])
        used[i] = True

        # Recurse
        solve(current, used, nums)

        # Backtrack
        current.pop()
        used[i] = False
```

### 🔥 Used In:
- Permutations
- Combination Sum
- N-Queens
- Sudoku
- Path Finding in grid/maze

---

## ✅ Phase 5 – Final Recap

| Template                               | Real Use Cases |
|----------------------------------------|----------------|
| ✅ Subsequence Pattern                 | Subsets, Sums, DP |
| ✅ Pick/Not Pick with Return          | Functional Recursion, Power Set |
| ✅ Tree Recursion with Backtracking   | Permutations, N-Queens, Grid Paths |
