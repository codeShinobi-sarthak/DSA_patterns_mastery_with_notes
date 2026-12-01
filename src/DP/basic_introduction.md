## 🧠 Phase 1: Foundations of Dynamic Programming 📘✨

### 🔍 What is Dynamic Programming (DP)?

> **Dynamic Programming is a method for solving problems by breaking them down into simpler subproblems, solving each subproblem once, and storing their results to avoid redundant work.**

It is used **only** when:
- ✅ **Overlapping Subproblems** exist
- ✅ The problem has an **Optimal Substructure**

---

### 🧠 Key Concepts

#### 🧩 1. Overlapping Subproblems

If your recursive solution recalculates the same subproblems again and again — **Bingo!** That’s a DP candidate 🎯

🧪 _Example:_
Fibonacci(5) = Fibonacci(4) + Fibonacci(3)  
But... Fibonacci(4) = Fibonacci(3) + Fibonacci(2)  
👉 We see Fibonacci(3) repeated — overlapping! 😲

---

#### 🧱 2. Optimal Substructure

A problem has **optimal substructure** if its optimal solution can be constructed from the optimal solutions of its subproblems.

🧪 _Example:_  
Shortest path from A to D via B and C depends on the shortest paths A→B, B→C, and C→D.

---

### 🧠 Memoization vs Tabulation

| 📊 Feature | 🧠 Memoization (Top-Down) | 🧮 Tabulation (Bottom-Up) |
|-----------|---------------------------|----------------------------|
| 🎯 Approach | Recursive + Caching | Iterative |
| 🧾 Structure | Function calls with cache | Filling table |
| 🚀 Speed | Faster for small inputs | Better for large input |
| 🧠 Stack | Uses Call Stack | No recursion |

---

#### 🔧 Memoization (Top-Down) — Python Style
```python
def fib(n: int, dp: dict[int, int]) -> int:
    if n <= 1:
        return n
    if n not in dp:
        dp[n] = fib(n - 1, dp) + fib(n - 2, dp)
    return dp[n]


# The most Pythonic way: let functools do the caching
from functools import cache

@cache
def fib_cached(n: int) -> int:
    if n <= 1:
        return n
    return fib_cached(n - 1) + fib_cached(n - 2)
```

---

#### 🧮 Tabulation (Bottom-Up) — Python Style
```python
def fib(n: int) -> int:
    if n <= 1:
        return n
    dp = [0] * (n + 1)
    dp[0], dp[1] = 0, 1
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    return dp[n]
```

---

### 🪄 Space Optimization

👉 Sometimes, you don’t need the whole `dp[]` list — just the **last few values**!

```python
def fib(n: int) -> int:
    if n <= 1:
        return n
    prev2, prev1 = 0, 1
    for _ in range(2, n + 1):
        prev2, prev1 = prev1, prev1 + prev2
    return prev1
```

🔥 **Boom!** O(n) → O(1) space with the same result!

---

### 🧪 Quick Checklist to Identify a DP Problem:

✅ Can you break the problem into subproblems?  
✅ Are subproblems reused?  
✅ Does the overall solution depend on smaller ones?  
✅ Can you store results to avoid recomputation?

If it’s all yes — DP it! 🧠🎯

---

Ready to dive into **Pattern 1️⃣: 1D DP** next? 🤓 