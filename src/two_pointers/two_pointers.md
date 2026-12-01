# 🚀 Two Pointers

The **Two Pointers** technique is an optimization strategy where you use two pointers to traverse an array (or linked list) efficiently instead of using nested loops.

---
## 🧠 What is the Two Pointers Technique?

#### It involves placing two pointers at different positions in a data structure and moving them strategically based on the problem’s conditions. This technique is mainly used in sorted arrays or linked lists to reduce the time complexity from O(n²) to O(n).

🔹 Types of Two Pointers:

1) **Opposite Ends (Start & End)** → Used in problems like Two Sum in Sorted Array or Palindrome Checking

2) **Same Direction (Slow & Fast)** → Used in Removing Duplicates, Finding Cycle in Linked Lists, Sliding Window, etc.

---

## 📌 **When to Use Two Pointers?**
✅ **Sorted Arrays or Linked Lists**  
✅ **Finding Pairs/Sums (e.g., Two Sum, Three Sum, etc.)**  
✅ **Reversing or Rotating Arrays**  
✅ **Merging Two Sorted Lists/Arrays**  
✅ **Removing Duplicates In-Place**

---

### 🔥 **Example 1: Two Sum in Sorted Array (Using Two Pointers)**
> **Problem:** Given a **sorted** array `arr[]` and a target sum `target`, find two numbers whose sum equals `target`.

#### ❌ **Brute Force Approach (O(n²))**
- Use **nested loops** to check all pairs. **Inefficient!**

#### ✅ **Optimized Approach (O(n)) – Two Pointers**
1. Place **one pointer at the start (`left`)** and another at the **end (`right`)**.
2. If `arr[left] + arr[right] == target`, return indices.
3. If the sum is **too small**, move `left` forward to increase it.
4. If the sum is **too large**, move `right` backward to decrease it.

```python
def two_sum(arr: list[int], target: int) -> list[int]:
    left, right = 0, len(arr) - 1

    while left < right:
        total = arr[left] + arr[right]

        if total == target:
            return [left, right]
        elif total < target:
            left += 1   # Need a bigger sum
        else:
            right -= 1  # Need a smaller sum

    return [-1, -1]  # No pair found


if __name__ == "__main__":
    arr = [1, 2, 3, 4, 6]
    target = 6
    result = two_sum(arr, target)
    print(result)  # Output: [1, 3] (2 + 4 = 6)
```
✅ **Time Complexity:** `O(n)` (Single pass, no nested loops!)  
✅ **Space Complexity:** `O(1)` (In-place, no extra space needed)

---

### 🔥 **Example 2: Removing Duplicates from a Sorted Array (In-Place)**
> **Problem:** Remove duplicates from a **sorted** array in **O(n)** time without extra space.

#### ✅ **Optimized Two Pointers Approach**
1. Use **one pointer (`i`) for placing unique elements**.
2. Use **another pointer (`j`) to scan the array**.
3. Whenever a **new unique element** is found, place it in the correct position.

```python
def remove_duplicates(arr: list[int]) -> int:
    if not arr:
        return 0

    i = 0  # Pointer for unique elements

    for j in range(1, len(arr)):
        if arr[j] != arr[i]:
            i += 1  # Move to the next position
            arr[i] = arr[j]  # Place the new unique element

    return i + 1  # New array length


if __name__ == "__main__":
    arr = [1, 1, 2, 2, 3, 4, 4, 5]
    new_length = remove_duplicates(arr)
    print(new_length)  # Output: 5 (Unique elements: {1,2,3,4,5})
```
✅ **Time Complexity:** `O(n)` (Single pass)  
✅ **Space Complexity:** `O(1)` (Modified in-place)

---

### 🎯 **More Problems to Try**
1️⃣ **Three Sum (Find all triplets that sum to zero)**  
2️⃣ **Move Zeroes to End (Without changing order of elements)**  
3️⃣ **Reverse a String (Using Two Pointers in-place)**