# 🟢 **Merge Intervals Pattern**

## 📌 **Concept**
The **Merge Intervals** pattern is used when solving problems that involve **overlapping intervals**. It is commonly used in **scheduling problems, meeting rooms, and range merging** scenarios.

**Key Idea:**
1. **Sort the intervals** based on their start times.
2. **Iterate** through the intervals and merge overlapping ones.
3. **Use a result list** to store the merged intervals.

---

## 🛠 **When to Use?**
✅ When given a list of intervals that may overlap.  
✅ When merging or processing overlapping time slots or ranges.  
✅ When finding free time between intervals.

---

## 🚀 **Algorithm**

1️⃣ **Sort** the intervals based on the start time.  
2️⃣ Initialize a **result list** with the first interval.  
3️⃣ Iterate through the intervals:
- If the current interval **overlaps** with the last merged interval, merge them.
- Otherwise, add the current interval as a new entry.  
  4️⃣ Return the merged list.

---

## 📍 **Example**

### **Problem:** Merge overlapping intervals
🔹 **Input:** `[[1,3], [2,6], [8,10], [15,18]]`  
🔹 **Output:** `[[1,6], [8,10], [15,18]]`

### **Explanation:**
- `[1,3]` and `[2,6]` overlap → Merge to `[1,6]`
- `[8,10]` has no overlap → Keep as is
- `[15,18]` has no overlap → Keep as is

---

## 💻 **Python Code Implementation**

```python
def merge(intervals: list[list[int]]) -> list[list[int]]:
    if not intervals:
        return []

    # Step 1: Sort intervals by start time
    intervals.sort(key=lambda interval: interval[0])

    current_interval = intervals[0]
    merged = [current_interval]

    # Step 2: Iterate through intervals
    for interval in intervals:
        current_end = current_interval[1]
        next_start, next_end = interval

        if next_start <= current_end:  # Overlapping intervals
            current_interval[1] = max(current_end, next_end)
        else:  # Non-overlapping interval, add to result
            current_interval = interval
            merged.append(current_interval)

    return merged


# Driver Code
if __name__ == "__main__":
    intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]
    result = merge(intervals)

    print("Merged Intervals:")
    for interval in result:
        print(interval)
```

---

## 📊 **Time & Space Complexity**

- **Time Complexity:** `O(N log N)` → Sorting takes `O(N log N)`, merging takes `O(N)`.
- **Space Complexity:** `O(N)` → Storing merged intervals.

---

## 🔥 **Variations & Similar Problems**
🔹 **Insert Interval** – Insert a new interval into a sorted list and merge.  
🔹 **Employee Free Time** – Find available time slots between intervals.  
🔹 **Meeting Rooms II** – Find the minimum number of meeting rooms required.

