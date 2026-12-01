## 📌 **Pattern 1: Sliding Window**
### 🔹 **What is Sliding Window?**
Sliding Window is an **optimization technique** used for problems involving **arrays or strings** where we need to find **contiguous subarrays** or **substrings** that satisfy a condition. Instead of using brute force (`O(n²)`), we use a **window that slides** over the data, reducing time complexity to `O(n)` in most cases.

---

## 🛠 **How It Works**
1. **Initialize a window (start and end pointers)**
2. **Expand the window** by moving the end pointer (`right += 1`)
3. **Check the condition** (sum, count, etc.)
4. If the condition is **violated**, **shrink the window** by moving the start pointer (`left += 1`)
5. Repeat until the array/string is fully processed

---

## 🔥 **Example Problem: Maximum Sum Subarray of Size K**
> **Problem:** Given an array `arr` and an integer `K`, find the **maximum sum** of any contiguous subarray of size `K`.

### **🧠 Brute Force Approach (`O(n²)`)**
Check all subarrays of size `K` and find the maximum sum.
```python
def max_sum_brute_force(arr: list[int], k: int) -> int:
    max_sum = float("-inf")
    for i in range(len(arr) - k + 1):
        window_sum = 0
        for j in range(i, i + k):
            window_sum += arr[j]
        max_sum = max(max_sum, window_sum)
    return max_sum


if __name__ == "__main__":
    arr = [2, 1, 5, 1, 3, 2]
    k = 3
    print(max_sum_brute_force(arr, k))  # Output: 9
```
🔴 **Issue:** This takes **O(n²)** time—too slow for large inputs.

---

### **✅ Optimized Sliding Window Approach (`O(n)`)**
- Maintain a **window of size K**
- Add the new element (`right += 1`) and remove the old element (`left += 1`)

```python
def max_sum_sliding_window(arr: list[int], k: int) -> int:
    max_sum = window_sum = 0
    left = 0

    for right in range(len(arr)):
        window_sum += arr[right]  # Add new element

        # When we reach window size K, check max & slide window
        if right >= k - 1:
            max_sum = max(max_sum, window_sum)
            window_sum -= arr[left]  # Remove leftmost element
            left += 1

    return max_sum


if __name__ == "__main__":
    arr = [2, 1, 5, 1, 3, 2]
    k = 3
    print(max_sum_sliding_window(arr, k))  # Output: 9
```
✅ **This Optimized to `O(n)`, much faster!**

---

## 📊 **When to Use Sliding Window?**
| Scenario | Sliding Window? |  
|------------|-----------------|  
| Fixed-size subarrays | ✅ Yes! |  
| Variable-size subarrays | ✅ Yes! |  
| Non-contiguous elements | ❌ No |  
| Finding all subarrays | ❌ No |  

---

## 🎯 **More Problems to Practice**
1️⃣ **Smallest Subarray with Sum ≥ Target**  
2️⃣ **Longest Substring with K Distinct Characters**  
3️⃣ **Fruits in Baskets (Max 2 types of fruits in a row)**  
4️⃣ **Longest Subarray with Sum ≤ Target**
---

Let's **go deeper** and cover **variable-size Sliding Window** next! This will prepare you for **more complex problems** like **longest substrings, smallest subarrays, etc.** 🚀

---

## 📌 **Variable-Size Sliding Window**
Unlike fixed-size, here `the window can expand and shrink dynamically` based on conditions.

---

### **🔥 Example: Smallest Subarray with Sum ≥ Target**
> **Problem:** Given an array `arr` and an integer `target_sum`, find the **length of the smallest contiguous subarray** whose sum is **≥ target_sum**. If no such subarray exists, return `0`.


### **🧠 Brute Force Approach (`O(n²)`)**
- Check `all subarrays` and find the smallest one meeting the condition.

```python
def min_subarray_length(arr: list[int], target_sum: int) -> int:
    n = len(arr)
    min_length = float("inf")

    for start in range(n):
        window_sum = 0
        for end in range(start, n):
            window_sum += arr[end]

            if window_sum >= target_sum:
                min_length = min(min_length, end - start + 1)
                break  # a longer subarray from this start can't be better

    return 0 if min_length == float("inf") else min_length


if __name__ == "__main__":
    arr = [2, 3, 1, 2, 4, 3]
    target_sum = 7
    print(min_subarray_length(arr, target_sum))  # Output: 2
```
🔴 **Problem:** Takes **O(n²)** time—too slow for large inputs.

---

### **✅ Optimized Sliding Window Approach (`O(n)`)**
- **Expand window** by adding `right` pointer.
- **Shrink window** when `sum ≥ target_sum`, updating `min_length`.
- **Continue until the entire array is processed.**

```python
def min_subarray_length(arr: list[int], target_sum: int) -> int:
    min_length = float("inf")
    window_sum = left = 0

    for right in range(len(arr)):
        window_sum += arr[right]  # Expand window

        while window_sum >= target_sum:  # Shrink window if condition met
            min_length = min(min_length, right - left + 1)
            window_sum -= arr[left]  # Remove leftmost element
            left += 1  # Move left forward

    return 0 if min_length == float("inf") else min_length


if __name__ == "__main__":
    arr = [2, 3, 1, 2, 4, 3]
    target_sum = 7
    print(min_subarray_length(arr, target_sum))  # Output: 2
```
✅ **Time Complexity:** `O(n)` (efficient!)

---

## 🔥 **Key Differences Between Fixed & Variable Size Sliding Window**
| Feature | Fixed-Size | Variable-Size |
|---------|-----------|--------------|
| Window size | Constant | Changes dynamically |
| Shrinking? | No | Yes |
| Common Use Case | Subarrays of fixed length (e.g., max sum of K elements) | Finding optimal-sized subarrays (e.g., shortest or longest valid window) |
| Complexity | `O(n)` | `O(n)` |

---

## 🎯 **More Problems to Try**
1️⃣ **Longest Substring with At Most K Distinct Characters**  
2️⃣ **Longest Substring Without Repeating Characters**  
3️⃣ **Fruits in Baskets (Max 2 types of fruits in a row)**