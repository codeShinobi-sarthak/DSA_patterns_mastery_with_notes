## 🧩 Pattern 3️⃣: **Grid DP** — “Paths in a 2D Grid” 📦➡️📦

---

### 📖 Concept Explanation

Grid DP problems involve:
- Navigating a **2D matrix/grid**
- Usually moving **right ⬅️ or down ⬇️**
- Goal: Find the **min/max/count of ways** to reach a cell.

⛳ Most common goals:
- 🔢 Count paths
- 💰 Minimize cost
- 🧱 Avoid obstacles

---

### 🧠 Typical DP Structure

We use a **2D DP array**: `dp[row][col]`  
It means: “What’s the best value I can achieve at (row, col)?”

---

### 🔥 Example Problem 1: **Unique Paths**

📜 **Problem:**  
Robot starts at `(0, 0)` and must reach `(m-1, n-1)` by only moving ⬇️ or ➡️. How many unique paths?

---

### 💡 Idea

To reach `dp[i][j]`, we can only come from:
- `dp[i-1][j]` (from above)
- `dp[i][j-1]` (from left)

So,

```
dp[i][j] = dp[i-1][j] + dp[i][j-1]
```

---

### 💻 Python Code

```python
def unique_paths(m: int, n: int) -> int:
    dp = [[0] * n for _ in range(m)]  # never [[0] * n] * m: that repeats one row

    # First row and column have only one path
    for i in range(m):
        dp[i][0] = 1
    for j in range(n):
        dp[0][j] = 1

    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = dp[i - 1][j] + dp[i][j - 1]

    return dp[m - 1][n - 1]
```

---

### 🔥 Example Problem 2: **Minimum Path Sum**

📜 **Problem:**  
Given a grid filled with non-negative numbers, find a path from `(0, 0)` to `(m-1, n-1)` that minimizes the sum.

---

### 🧠 Transition

From top or left, choose the one with **minimum cost**:

```
dp[i][j] = grid[i][j] + min(dp[i-1][j], dp[i][j-1])
```

---

### 💻 Python Code

```python
def min_path_sum(grid: list[list[int]]) -> int:
    m, n = len(grid), len(grid[0])
    dp = [[0] * n for _ in range(m)]

    dp[0][0] = grid[0][0]

    # Fill first row and col
    for i in range(1, m):
        dp[i][0] = dp[i - 1][0] + grid[i][0]
    for j in range(1, n):
        dp[0][j] = dp[0][j - 1] + grid[0][j]

    # Fill rest of grid
    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = grid[i][j] + min(dp[i - 1][j], dp[i][j - 1])

    return dp[m - 1][n - 1]
```

---

### 🪄 Bonus: Space Optimization

You only need the **previous row or column**, so you can reduce space from `O(m*n)` ➡️ `O(n)`

```python
def unique_paths_optimized(m: int, n: int) -> int:
    dp = [1] * n  # first row

    for _ in range(1, m):
        for j in range(1, n):
            dp[j] += dp[j - 1]

    return dp[n - 1]
```

---

### 🧠 Visualization of Path Count

For 3x3 Grid:

```
1 1 1
1 2 3
1 3 6  <- total paths to reach each cell
```

---

### 🎯 Real Interview Problems

| 🧩 Problem | 💡 Platform |
|-----------|-------------|
| Unique Paths | LeetCode Medium |
| Minimum Path Sum | LeetCode Medium |
| Unique Paths II (with obstacles) | LeetCode Medium |
| Max Path Sum in Grid | Coding Ninjas, GFG |
| Cherry Pickup I/II | LeetCode Hard |

---