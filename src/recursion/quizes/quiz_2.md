## 🧠 Phase 3 Quiz – "Recursion with Arrays & Strings"

### ✅ Rules:
- No loops allowed!
- Think in terms of: **base case + recursive call**
- Try in your head first, then write code if stuck

---

### 🧩 Q1: What will this print?

```python
def mystery(arr, index):
    if index == len(arr):
        return
    mystery(arr, index + 1)
    print(arr[index], end=" ")

arr = [10, 20, 30]
mystery(arr, 0)
```

> A. 10 20 30  
> B. 30 20 10  
> C. 0 1 2  
> D. Nothing (infinite recursion)

---

### 🧩 Q2: What's the base case for checking if an array is sorted?

```python
def is_sorted(arr, index):
    # ??? base case
    return arr[index] < arr[index + 1] and is_sorted(arr, index + 1)
```

> A. `index == len(arr)`  
> B. `index == 0`  
> C. `index == len(arr) - 1`  
> D. `index == len(arr) - 2`

---

### 🧩 Q3: What’s the result of this function for `reverse("abc")`?

```python
def reverse(text):
    if len(text) == 0:
        return ""
    return reverse(text[1:]) + text[0]
```

> A. "abc"  
> B. "bac"  
> C. "cba"  
> D. "bca"

---

### 🧩 Q4: Which function is best for finding all indices of `target` in array?

> A.
```python
def find_index(arr, index, target) -> int: ...
```

> B.
```python
def find_all(arr, index, target, result: list) -> None: ...
```

> C.
```python
def find_all(arr, target) -> int: ...
```

> D.
```python
def has_index(arr, target) -> bool: ...
```

---

### 🧩 Q5: What’s the output of this?

```python
def is_palindrome(s, start, end):
    if start >= end:
        return True
    return s[start] == s[end] and is_palindrome(s, start + 1, end - 1)

print(is_palindrome("madam", 0, 4))
```

> A. False  
> B. True  
> C. Error  
> D. infinite recursion
