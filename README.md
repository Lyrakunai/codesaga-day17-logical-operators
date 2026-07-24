# 🐍 Codesaga Day 17 - Logical Operators with Conditions

## 📚 Topics Covered
- Logical Operators
  - `and`
  - `or`
  - `not`
- Using logical operators with `if`
- Combining multiple conditions
- Range checking
- Divisible and not divisible conditions
- Operator precedence (`not > and > or`)
- Using brackets `()` for correct logical grouping
- Debugging logical conditions



## 🧠 What I Learned Today

### ✅ `and`
- All conditions must be `True`.
- If one condition becomes `False`, the whole result becomes `False`.

### ✅ `or`
- Only one condition needs to be `True`.
- It becomes `False` only when all conditions are `False`.

### ✅ `not`
- Reverses the result.
- `True → False`
- `False → True`

### ✅ Combining Conditions
- Multiple conditions can be combined using `and`, `or`, and `not`.
- Complex logic becomes easier when conditions are broken into small parts.

### ✅ Range Checking
Example:
- Number is between 1 and 100.
- Number is between 10 and 20.

### ✅ Divisibility Checking
- `num % 2 == 0` → Even
- `num % 2 != 0` → Odd
- `num % 5 == 0` → Divisible by 5
- `num % 5 != 0` → Not divisible by 5

### ✅ Operator Precedence
Python checks operators in this order:

1. `not`
2. `and`
3. `or`

Because of this, brackets `()` should be used whenever the intended logic is not obvious.

### ✅ Debugging
- Checked logical mistakes caused by missing brackets.
- Practiced reading complex conditions step by step instead of guessing.



## 💡 Key Takeaways
- Read every condition separately.
- Find the `True`/`False` value of each part.
- Combine the results using logical operators.
- Never ignore operator precedence.
- Use brackets to make logic clear and avoid bugs.



## 🚀 Status
✅ Day 17 Completed
