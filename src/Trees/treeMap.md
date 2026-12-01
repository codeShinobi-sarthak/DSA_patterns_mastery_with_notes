# TreeMap (`SortedDict`) - DSA Pattern Notes

## 1. Introduction to TreeMap

- Python has **no built-in TreeMap**. The usual choice is **`SortedDict`** from the third-party **`sortedcontainers`** package (`pip install sortedcontainers`, also available on LeetCode).
- It is a **`dict` subclass that keeps its keys in a sorted list** (a list of small sublists, not a Red-Black Tree).
- It maintains **keys in sorted order (ascending by default)**.
- Provides **logarithmic time complexity (O(log N))** for **insert and remove**, and **O(1)** lookup by key.

## 2. Key Properties of TreeMap

- ✅ **Sorted Order**: Automatically sorts keys in ascending order.
- ✅ **Balanced BST behaviour**: Works like a balanced Binary Search Tree, using **sorted lists** internally.
- ✅ **`None` Keys Not Allowed**: Keys must be comparable with each other, so `None` can't be mixed with other keys. Multiple `None` values are fine.
- ✅ **Iterate in Sorted Order**: Looping over it visits keys in sorted order.
- ✅ **Navigation Support**: `bisect_left`, `bisect_right`, `irange` and `peekitem` give you advanced navigation.

## 3. When to Use TreeMap?

🔹 **When sorting is required**: If elements must be stored in a sorted order.

🔹 **Range-based operations**: Finding elements in a range (e.g., values between X and Y).

🔹 **Logarithmic Time Complexity**: Need O(log N) performance with sorting benefits.

🔹 **Floor, Ceiling, Higher, Lower Keys**: TreeMap supports these efficiently.

## 4. Important Operations & Complexity

| Operation        | Complexity |
|-----------------|------------|
| Insert (`d[k] = v`) | O(log N)   |
| Delete (`del d[k]`) | O(log N)   |
| Search (`d.get`)    | O(1)       |
| Floor Key           | O(log N)   |
| Ceiling Key         | O(log N)   |
| First Key           | O(1)       |
| Last Key            | O(1)       |

## 5. Important `SortedDict` Methods

### 🔹 Basic Operations
| Method                 | Description |
|------------------------|-------------|
| `d[key] = value`      | Inserts a key-value pair. |
| `d.get(key)`          | Retrieves value for a key. |
| `del d[key]` / `d.pop(key)` | Deletes a key. |
| `key in d`            | Checks if key exists. |
| `len(d)`              | Returns size of the map. |

### 🔹 Navigation Methods (Sorted Operations)
| Expression (`i` = index)               | Description |
|----------------------------------------|-------------|
| `d.peekitem(0)[0]`                     | Returns first (smallest) key. |
| `d.peekitem(-1)[0]`                    | Returns last (largest) key. |
| `i = d.bisect_right(key) - 1`          | Floor: greatest key ≤ given key. |
| `i = d.bisect_left(key)`               | Ceiling: smallest key ≥ given key. |
| `i = d.bisect_left(key) - 1`           | Lower: greatest key < given key. |
| `i = d.bisect_right(key)`              | Higher: smallest key > given key. |

> ⚠️ The key is then `d.keys()[i]`. First check that `0 <= i < len(d)`: otherwise no such key exists (and `-1` would silently wrap to the last key).

## 6. Python Implementation

### 🔹 Basic `SortedDict` Usage
```python
from sortedcontainers import SortedDict

tree_map = SortedDict()

tree_map[3] = "Three"
tree_map[1] = "One"
tree_map[2] = "Two"
tree_map[5] = "Five"

print("TreeMap:", dict(tree_map))  # Output: {1: 'One', 2: 'Two', 3: 'Three', 5: 'Five'}
print("First Key:", tree_map.peekitem(0)[0])  # Output: 1
print("Last Key:", tree_map.peekitem(-1)[0])  # Output: 5
```

### 🔹 Using Navigable Methods
```python
from sortedcontainers import SortedDict


def key_at(d: SortedDict, i: int):
    return d.keys()[i] if 0 <= i < len(d) else None


def floor_key(d, key):
    return key_at(d, d.bisect_right(key) - 1)


def ceiling_key(d, key):
    return key_at(d, d.bisect_left(key))


def lower_key(d, key):
    return key_at(d, d.bisect_left(key) - 1)


def higher_key(d, key):
    return key_at(d, d.bisect_right(key))


tree_map = SortedDict({10: "Ten", 20: "Twenty", 30: "Thirty"})

print("Floor Key (25):", floor_key(tree_map, 25))      # Output: 20
print("Ceiling Key (25):", ceiling_key(tree_map, 25))  # Output: 30
print("Lower Key (20):", lower_key(tree_map, 20))      # Output: 10
print("Higher Key (20):", higher_key(tree_map, 20))    # Output: 30
```

## 7. Variations of TreeMap

### 🔹 Thread-Safe Usage
- `SortedDict` is **not thread-safe**, and the standard library has no concurrent sorted map.
- Protect every read and write with a **`threading.Lock`**.
- Needed only for **multi-threaded applications**.

### 🔹 Custom Key Function in `SortedDict`
- By default, `SortedDict` sorts in **natural order** (ascending).
- We can pass a **custom key function** to change sorting order.

```python
from sortedcontainers import SortedDict

desc_map = SortedDict(lambda k: -k)  # sort by negated key -> descending
desc_map[1] = "A"
desc_map[3] = "C"
desc_map[2] = "B"

print("Descending TreeMap:", dict(desc_map))  # Output: {3: 'C', 2: 'B', 1: 'A'}
```

## 8. Best Practices & Optimization

✅ Use **`SortedDict` when sorting is needed** instead of a plain `dict`.  
✅ Use **`bisect_left` / `bisect_right` / `irange`** for efficient range queries.  
✅ Use a **`threading.Lock`** for multi-threading scenarios.  
✅ Use a **custom key function** for descending order or custom sorting.
