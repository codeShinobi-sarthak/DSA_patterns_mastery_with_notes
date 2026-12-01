# 🌟 Phase 3: Recursion with Arrays & Strings

> ✅ **Goal:** Learn how to use recursion for traversing and solving problems on arrays and strings (without using loops!).  
This builds your *pattern recognition* and gets you ready for backtracking later.

---

## 🎯 Key Skills in This Phase

- How to pass and modify arrays/strings recursively
- How to track indices and results
- How to build logic without using loops

---

## 🧪 Problem Set

### 🧩 1. Print Elements of an Array

**Given:** `arr = {1, 2, 3, 4}`  
**Task:** Print all elements recursively

```python
def print_array(arr: list[int], index: int) -> None:
    if index == len(arr):
        return
    print(arr[index])
    print_array(arr, index + 1)
```

---

### 🧩 2. Find Maximum Element in Array

```python
def max_in_array(arr: list[int], index: int) -> int:
    if index == len(arr) - 1:
        return arr[index]
    return max(arr[index], max_in_array(arr, index + 1))
```

---

### 🧩 3. Check if Array is Sorted (Strictly Increasing)

```python
def is_sorted(arr: list[int], index: int) -> bool:
    if index == len(arr) - 1:
        return True
    return arr[index] < arr[index + 1] and is_sorted(arr, index + 1)
```

---

### 🧩 4. Linear Search (Find target in array)

```python
def linear_search(arr: list[int], index: int, target: int) -> bool:
    if index == len(arr):
        return False
    if arr[index] == target:
        return True
    return linear_search(arr, index + 1, target)
```

---

### 🧩 5. All Indices of a Target in Array

```python
def find_all_indices(arr: list[int], index: int, target: int, result: list[int]) -> None:
    if index == len(arr):
        return
    if arr[index] == target:
        result.append(index)
    find_all_indices(arr, index + 1, target, result)
```

---

### 🧩 6. Reverse a String Recursively (in-place if possible)

```python
def reverse(text: str) -> str:
    if len(text) <= 1:
        return text
    return reverse(text[1:]) + text[0]
```

🧠 *Challenge:* Strings are immutable in Python, so try reversing a **list of characters** in-place using a helper method with `start` and `end` pointers.

---

## 📝 Bonus Challenge: Palindrome Check (String)

```python
def is_palindrome(text: str, start: int, end: int) -> bool:
    if start >= end:
        return True
    return text[start] == text[end] and is_palindrome(text, start + 1, end - 1)
```

---

## 📊 Phase 3 Progress Checklist

| Problem                                | Status ✅ |
|----------------------------------------|-----------|
| Print array elements                   |           |
| Max in array                           |           |
| Check if array is sorted               |           |
| Linear search                          |           |
| Find all indices                       |           |
| Reverse string                         |           |
| Palindrome check (bonus)              |           |

---

# Now to Quiz-2