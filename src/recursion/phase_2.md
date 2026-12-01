# 📘 Phase 2: Baby Steps – Basic Recursion Practice

---

## 🔰 Format for Each Problem:
- **Problem Name & Description**
- **Recursive Approach**
- **Base Case + Recursive Case**
- **Python Code**
- **Dry Run or Tree Visualization**

---

### 🧪 Problem 1: Print Numbers from N to 1

**Goal:** Print all numbers from N down to 1 using recursion.

🔍 **Base case:** `if n == 0: return`  
🔁 **Recursive case:** print n, call with `n - 1`

```python
def print_n_to_1(n: int) -> None:
    if n == 0:
        return
    print(n)
    print_n_to_1(n - 1)
```

📊 **Dry Run for `n = 3`:**
```
print_n_to_1(3) → prints 3
print_n_to_1(2) → prints 2
print_n_to_1(1) → prints 1
print_n_to_1(0) → returns
```

---

### 🧪 Problem 2: Print Numbers from 1 to N

Just a reverse of the above problem!

🔍 **Base case:** `if n == 0: return`  
🔁 **Recursive case:** call with `n - 1`, then print n

```python
def print_1_to_n(n: int) -> None:
    if n == 0:
        return
    print_1_to_n(n - 1)
    print(n)
```

💡 *Think of it like going deep first, then printing on the way back up.*

---

### 🧪 Problem 3: Sum of First N Natural Numbers

**Goal:** Return the sum of numbers from 1 to N

🔍 **Base case:** `if n == 0: return 0`  
🔁 **Recursive case:** `return n + sum_n(n - 1)`

```python
def sum_n(n: int) -> int:  # named sum_n so it doesn't hide the built-in sum()
    if n == 0:
        return 0
    return n + sum_n(n - 1)
```

📊 **Trace for `sum_n(3)`**
```
sum_n(3) → 3 + sum_n(2)
            → 2 + sum_n(1)
                → 1 + sum_n(0)
                  → 0
→ Returns: 3 + 2 + 1 + 0 = 6
```

---

### 🧪 Problem 4: Factorial of N

**Goal:** Return factorial of a number `n`

🔍 **Base case:** `if n == 0: return 1`  
🔁 **Recursive case:** `return n * factorial(n - 1)`

```python
def factorial(n: int) -> int:
    if n == 0:
        return 1
    return n * factorial(n - 1)
```

---

### 🧪 Problem 5: Fibonacci Number (Nth term)

**Goal:** Return the Nth Fibonacci number  
Sequence: `0, 1, 1, 2, 3, 5, 8, 13, ...`

🔍 **Base case:**
- `if n == 0: return 0`
- `if n == 1: return 1`

🔁 **Recursive case:** `fib(n - 1) + fib(n - 2)`

```python
def fib(n: int) -> int:
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fib(n - 1) + fib(n - 2)
```

📛 **Note:** This has **overlapping subproblems** → slow for big `n`. You’ll fix it later with **Memoization (DP)**.

---

### 🧪 Problem 6: Reverse a String

```python
def reverse(text: str, index: int) -> None:
    if index == -1:
        return
    print(text[index], end="")
    reverse(text, index - 1)
```

🔁 Recursive case: print current char and call on smaller string.

You can also return a reversed string using:
```python
def reverse(s: str) -> str:
    if len(s) == 0:
        return ""
    return reverse(s[1:]) + s[0]

# Without recursion, Python can reverse a string with slicing: s[::-1]
```

---

### ✅ Phase 2 Progress Checklist

| Problem                       | Status ✅ |
|------------------------------|-----------|
| Print N to 1                 |           |
| Print 1 to N                 |           |
| Sum of N natural numbers     |           |
| Factorial                    |           |
| Fibonacci                    |           |
| Reverse a string             |           |
