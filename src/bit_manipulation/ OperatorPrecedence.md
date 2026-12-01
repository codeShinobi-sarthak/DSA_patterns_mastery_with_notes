

Here’s the classic **Python Operator Precedence Table** (note: it differs from C, C++, etc.) —

| Precedence | Operator(s)                | Description                        | Associativity   |
|:-----------|:----------------------------|:-----------------------------------|:----------------|
| 1 (Highest) | `(...)`, `[...]`, `{...}`   | Parentheses, list/dict/set/tuple displays | Left to Right |
| 2           | `x[i]`, `x[i:j]`, `f(x)`, `x.attr` | Indexing, slicing, function call, attribute access | Left to Right |
| 3           | `await x`                   | Await expression                   | —              |
| 4           | `**`                        | Exponentiation                     | Right to Left  |
| 5           | `+x`, `-x`, `~x`            | Unary plus, minus, bitwise NOT     | Right to Left  |
| 6           | `*`, `@`, `/`, `//`, `%`    | Multiplication, matrix multiply, division, floor division, modulo | Left to Right |
| 7           | `+`, `-`                    | Addition, subtraction              | Left to Right  |
| 8           | `<<`, `>>`                  | Bitwise shift operators            | Left to Right  |
| 9           | `&`                         | Bitwise AND                        | Left to Right  |
| 10          | `^`                         | Bitwise XOR                        | Left to Right  |
| 11          | `\|`                        | Bitwise OR                         | Left to Right  |
| 12          | `in`, `not in`, `is`, `is not`, `<`, `<=`, `>`, `>=`, `!=`, `==` | Membership, identity, comparisons | Chained |
| 13          | `not x`                     | Logical NOT                        | Right to Left  |
| 14          | `and`                       | Logical AND                        | Left to Right  |
| 15          | `or`                        | Logical OR                         | Left to Right  |
| 16          | `x if c else y`             | Conditional (ternary) expression   | Right to Left  |
| 17          | `lambda`                    | Anonymous function                 | —              |
| 18 (Lowest) | `:=`                        | Assignment expression (walrus)     | Right to Left  |

---

🌟 **Quick beautiful observations:**
- **Highest precedence**: **`()`** — parenthesized expressions, then calls and indexing, are performed first.
- **Lowest precedence**: **`:=`** — it assigns a value inside a larger expression.
- **Assignment statements** like `=`, `+=`, etc., are not operators in Python; the right-hand side is fully evaluated before assigning.
- **Bitwise operators bind tighter than comparisons**: `n & 1 == 0` means `(n & 1) == 0` in Python (in C-style languages it means `n & (1 == 0)`).
- There is **no `++`, `--` or `>>>`** in Python.
