# 🧠 Phase 4 (part-1) – Backtracking & Recursive Search

> ✅ **Goal:** Learn how to *try all possibilities*, *backtrack when needed*, and *build solutions step-by-step*.  
> This is the core of problems like **N-Queens**, **Sudoku Solver**, and **Combinations**.

---

## 🌱 What is Backtracking?

> "Try → Check → Backtrack → Try Next"

You explore possible solutions using recursion, **undo** the step (backtrack) when the current path fails, and **try other paths**.

> 🧩 Classic structure:
```python
def backtrack(...):
    if solution_found:
        return

    for choice in choices:
        make choice
        backtrack(...)
        undo choice  # 🔙 backtrack step
```

---

## 🧪 Core Problems to Master Backtracking

### 🧩 1. Subsets (Power Set)
📦 Input: `[1, 2, 3]`  
🎯 Output: `[[], [1], [2], [1,2], [3], [1,3], [2,3], [1,2,3]]`

```python
def subsets(nums: list[int], index: int, current: list[int], result: list[list[int]]) -> None:
    if index == len(nums):
        result.append(current.copy())
        return

    # include
    current.append(nums[index])
    subsets(nums, index + 1, current, result)

    # exclude (Backtrack part)
    current.pop()
    subsets(nums, index + 1, current, result)
```

---

### 🧩 2. Subset Sum (Find all subset sums)

```python
def subset_sums(arr: list[int], i: int, total: int, result: list[int]) -> None:
    if i == len(arr):
        result.append(total)
        return

    # include
    subset_sums(arr, i + 1, total + arr[i], result)

    # exclude
    subset_sums(arr, i + 1, total, result)
```

---

### 🧩 3. Generate All Permutations

📦 Input: `[1,2,3]`  
🎯 Output: `[1,2,3], [1,3,2], [2,1,3]...`

```python
def permute(nums: list[int], index: int, result: list[list[int]]) -> None:
    if index == len(nums):
        result.append(nums.copy())
        return

    for i in range(index, len(nums)):
        nums[index], nums[i] = nums[i], nums[index]
        permute(nums, index + 1, result)
        nums[index], nums[i] = nums[i], nums[index]  # backtrack

# Built-in alternative: itertools.permutations(nums)
```

---

### 🧩 4. Palindrome Partitioning

📦 Input: `"aab"`  
🎯 Output: `[["a", "a", "b"], ["aa", "b"]]`

```python
def partition(s: str, start: int, path: list[str], result: list[list[str]]) -> None:
    if start == len(s):
        result.append(path.copy())
        return

    for end in range(start, len(s)):
        substr = s[start:end + 1]
        if substr == substr[::-1]:  # palindrome check
            path.append(substr)
            partition(s, end + 1, path, result)
            path.pop()
```

---

## 👑 Bonus Challenges (Once You’re Confident)

- 🔥 **N-Queens Problem**
- 🔥 **Sudoku Solver**
- 🔥 **Word Search**
- 🔥 **Combination Sum**
- 🔥 **Rat in a Maze**

---

## 📊 Phase 4 Checklist

| Problem                        | Done? ✅ |
|-------------------------------|----------|
| Subsets (Power Set)           |          |
| Subset Sums                   |          |
| All Permutations              |          |
| Palindrome Partitioning       |          |
| Combination Sum               |          |
| N-Queens / Sudoku / Maze      |          |

---