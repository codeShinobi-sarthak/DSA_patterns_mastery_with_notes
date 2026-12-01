# 🧠 Phase 4 (part-2) –  Recursion in Trees & Linked Lists

> ✅ **Goal:** Learn how recursion powers tree traversal, depth calculations, path finding, and recursive manipulation of linked lists.

---

> 🐍 The snippets assume a `TreeNode` class (`val`, `left`, `right`) and a `ListNode` class (`val`, `next`).  
> Add `from __future__ import annotations` (or define the classes first) so the type hints work on every Python 3 version.

## 🧠 Part 1: **Tree Recursion Patterns**

### 🔹 Pattern 1: DFS Traversals (Preorder, Inorder, Postorder)

```python
# Inorder: Left → Node → Right
def inorder(root: TreeNode | None) -> None:
    if root is None:
        return
    inorder(root.left)
    print(root.val, end=" ")
    inorder(root.right)
```

- ✅ Preorder → `Node → Left → Right`
- ✅ Postorder → `Left → Right → Node`

---

### 🔹 Pattern 2: Find Height (Max Depth)

```python
def height(root: TreeNode | None) -> int:
    if root is None:
        return 0
    return 1 + max(height(root.left), height(root.right))
```

📌 Pattern: **Bottom-up recursion**  
💡 Key: Return value bubbles up from the children.

---

### 🔹 Pattern 3: Count Paths / Path Sum / Root-to-Leaf

```python
def has_path_sum(root: TreeNode | None, target: int) -> bool:
    if root is None:
        return False
    if root.left is None and root.right is None:
        return root.val == target

    return (has_path_sum(root.left, target - root.val) or
            has_path_sum(root.right, target - root.val))
```

📌 Pattern: **Top-down decision making**, no return value building (in simpler form).

---

### 🔹 Pattern 4: Lowest Common Ancestor (LCA)

```python
def lca(root: TreeNode | None, p: TreeNode, q: TreeNode) -> TreeNode | None:
    if root is None or root is p or root is q:
        return root

    left = lca(root.left, p, q)
    right = lca(root.right, p, q)

    if left and right:
        return root  # current is LCA
    return left or right
```

📌 **Divide and conquer** with return values.

---

## 🔗 Part 2: **Linked List Recursion Patterns**

### 🔹 Pattern 1: Reverse a Linked List Recursively

```python
def reverse(head: ListNode | None) -> ListNode | None:
    if head is None or head.next is None:
        return head
    new_head = reverse(head.next)
    head.next.next = head
    head.next = None
    return new_head
```

🧠 **Recursive unwinding** does the reversal magic.

---

### 🔹 Pattern 2: Find Mid Node (Helper for Rec Merge Sort)

```python
def find_mid(head: ListNode) -> ListNode:
    slow = fast = head
    while fast and fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next
    return slow
```

📌 Used in **Divide & Conquer** patterns.

---

### 🔹 Pattern 3: Merge Two Sorted Linked Lists (Recursively)

```python
def merge(l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
    if l1 is None:
        return l2
    if l2 is None:
        return l1

    if l1.val < l2.val:
        l1.next = merge(l1.next, l2)
        return l1
    else:
        l2.next = merge(l1, l2.next)
        return l2
```

💡 You can use this as part of **Merge Sort** too.

---

### 🔹 Pattern 4: Check Palindrome (Recursive Two Pointer)

```python
def is_palindrome(head: ListNode | None) -> bool:
    front_pointer = head

    def recursively_check(current: ListNode | None) -> bool:
        nonlocal front_pointer
        if current is None:
            return True
        if not recursively_check(current.next):
            return False
        is_equal = current.val == front_pointer.val
        front_pointer = front_pointer.next
        return is_equal

    return recursively_check(head)
```

🔥 Classic recursive technique using stack-like behavior.

---

## ✅ Phase 5 Checklist

| Pattern                              | Mastered? ✅ |
|--------------------------------------|--------------|
| Tree Traversals (in/pre/post)        |              |
| Max Depth / Height                   |              |
| Root-to-leaf Path / Path Sum         |              |
| Lowest Common Ancestor (LCA)         |              |
| Reverse Linked List (Recursive)      |              |
| Merge Two Sorted Lists               |              |
| Find Middle Node (LL)                |              |
| Palindrome Check in LL               |              |

