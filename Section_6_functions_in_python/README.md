# Functions in Python

## What is a Function?

A **function** is a reusable block of code.

Instead of writing the same code again and again, write it once and **call** it whenever you need it.

```python
def hello():
    print("Hello, World!")

hello()
```

> **Remember:** `def` = define, `()` = call.

---

## Notes

![Functions in Python](./notes/img_functions_in_python.png)

![Functions: Scope and More](./notes/img_functions_scope_modules.png)

---

## Files in this section

| File | Topic |
|------|--------|
| `1-hello-funcation.py` | Define and call a function |
| `2-more-about-funcations.py` | Reuse a function for real tasks |
| `3-Scop-and-name-in-funcation.py` | Scope and the LEGB rule |
| `4-non-local-vs-global-sopes.py` | `global` vs `nonlocal` |
| `5-handling-arguments.py` | Positional, keyword, default, `*args`, `**kwargs` |
| `6-multiple-return.py` | Return more than one value |
| `7-lambdas-pure-vs-impure.py` | Lambda, pure vs impure functions |
| `8-documenting-and-builtin-functions.py` | Docstrings and built-in functions |
| `9-imports-modules-and-init.py` | Imports, modules, and `__init__.py` |

How to run a file:

```bash
py -3 "Section_6_functions_in_python/1-hello-funcation.py"
```

---

## 1. Define and Call

```python
def hello(name):
    print(f"Hello, {name}!")

hello("John")
```

**Output:**

```text
Hello, John!
```

> **Think:** define once, call many times.

---

## 2. Parameters, Arguments, and Default Values

- **Parameter** = the name the function receives
- **Argument** = the real value you pass
- **Default** = used when you skip that argument

```python
def make_chai(size, sugar=1):
    print(f"{size} chai with {sugar} sugar")

make_chai("small")
make_chai("large", 2)
make_chai(size="medium", sugar=0)
```

---

## 3. `return`

`print` shows a value. `return` sends a value back so you can save it.

```python
def calculate_bill(cups, price):
    return cups * price

print(calculate_bill(3, 50))
```

**Output:**

```text
150
```

> **Important:** after `return`, the function stops.

---

## 4. Scope and LEGB

Python looks up a name in this order:

1. **L** Local — inside this function
2. **E** Enclosing — outer function
3. **G** Global — top of the file
4. **B** Built-in — `print`, `len`, ...

> **Remember:** the nearest name wins.

---

## 5. `global` vs `nonlocal`

| Keyword | What it changes |
|---------|-----------------|
| `global` | A variable at the top of the file |
| `nonlocal` | A variable in the outer function |

Chai shop example:

- shop total cups = `global`
- one cashier's shift count = `nonlocal`

```python
total_cups_sold = 0

def sell_chai(cups):
    global total_cups_sold
    total_cups_sold += cups
```

```python
def start_shift(cashier):
    cups_this_shift = 0

    def take_order(cups):
        nonlocal cups_this_shift
        cups_this_shift += cups

    return take_order
```

---

## 6. Handling Arguments

```python
def add_toppings(chai, *toppings):
    print(chai, "toppings:", toppings)

def print_order(**details):
    print(details)
```

| Style | Meaning |
|-------|---------|
| positional | order matters |
| keyword | `name=value` |
| `*args` | extra values as a tuple |
| `**kwargs` | extra names as a dict |

---

## 7. Multiple Return

A function can return more than one value. Python packs them as a tuple.

```python
def make_bill(cups, price_per_cup):
    subtotal = cups * price_per_cup
    vat = subtotal * 0.10
    total = subtotal + vat
    return subtotal, vat, total

subtotal, vat, total = make_bill(3, 50)
```

**Output:**

```text
150  15.0  165.0
```

---

## 8. Lambda, Pure vs Impure

A **lambda** is a short one-line function.

```python
prices = [50, 80, 120]
cheap = list(filter(lambda price: price < 100, prices))
```

- **Pure:** same input, same output, no outside change
- **Impure:** changes outside data, like a shop total

---

## 9. Docstrings and Built-in Functions

A **docstring** is the first string inside a function. It explains what the function does.

```python
def calculate_bill(cups, price_per_cup):
    """Return the total bill for a chai order."""
    return cups * price_per_cup

print(calculate_bill.__doc__)
```

Built-in functions are already provided by Python: `len`, `max`, `min`, `sum`, `round`, `sorted`, `print`.

---

## 10. Imports, Modules, and `__init__.py`

- **module** = one `.py` file, like `chai_utils.py`
- **package** = a folder with `__init__.py`, like `chai_shop/`
- **import** = use code from another file without copying it

```python
import chai_utils
from chai_shop import SHOP_NAME, today_menu, add_vat
```

`__init__.py` marks the folder as a package and can re-export names.

---

## Final Cheat Sheet

| Tool | Meaning |
|------|---------|
| `def` | Create a function |
| `()` | Call it |
| parameter | Placeholder |
| argument | Real value |
| `return` | Send result back |
| `global` | File variable |
| `nonlocal` | Outer function variable |
| `lambda` | Tiny function |
| module | One `.py` file |
| package | Folder + `__init__.py` |

---

## Main Idea

A function tells Python:

> "Write this once, use it whenever you need it."
