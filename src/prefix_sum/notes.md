
# 🧠 Prefix Sum Pattern (Cumulative Sum)

## 📌 Definition:
**Prefix Sum** is a technique to preprocess an array to get the **sum of elements from index 0 to i** in constant time.

```python
prefix_sum[i] = prefix_sum[i - 1] + nums[i]
```

---

## 💡 When to Use:
- When you need to find **sum of elements in a range [i, j]** repeatedly.
- When the problem involves **finding subarrays with a given sum**.
- Works best when combined with **Hash Map** to store prefix sums and their counts.

---

## ✅ Core Idea: (Important)
 For any subarray `nums[i..j]`, the sum can be calculated as:
```text
sum(i..j) = prefix_sum[j] - prefix_sum[i - 1]
```

If `prefix_sum[j] - prefix_sum[i - 1] == k`, then the subarray from `i` to `j` has sum = `k`.

---

## 🧾 Python Implementation of Prefix Sum:
```python
prefix_sum = [0] * (len(nums) + 1)
for i in range(len(nums)):
    prefix_sum[i + 1] = prefix_sum[i] + nums[i]

# One-liner with the standard library:
# from itertools import accumulate
# prefix_sum = list(accumulate(nums, initial=0))
```

---

## 🔥 Prefix Sum + Hash Map Trick

Used to count subarrays with a given sum in **O(n)**:

```python
from collections import defaultdict

seen = defaultdict(int)
seen[0] = 1  # base case

prefix_sum = count = 0
for num in nums:
    prefix_sum += num
    count += seen.get(prefix_sum - k, 0)
    seen[prefix_sum] += 1
```

---

## 🧠 Key Use Cases:
| Use Case                                  | Technique                         |
|-------------------------------------------|-----------------------------------|
| Sum of subarray in O(1)                   | Precompute `prefix_sum` list      |
| Count subarrays with sum `k`              | Use prefix sum + Hash Map          |
| Longest subarray with sum `k`             | Hash Map + store earliest index    |
| 2D prefix sum for submatrices             | Use 2D prefix matrix              |
| Range sum queries                         | Precompute prefix sum             |

---

## ⚠️ Pitfalls to Avoid:
- Don’t forget the base case: `seen[0] = 1`
- Python integers never overflow, but fixed-width types (e.g., NumPy `int32`) can
- Prefix sum works for **contiguous subarrays** only
