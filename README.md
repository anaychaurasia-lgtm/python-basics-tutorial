# 7-Day Python Learning Plan

Welcome! This folder is a step-by-step, hands-on plan to help you learn Python from scratch. Each day focuses on a small set of core concepts and includes runnable scripts with line-by-line comments explaining **what** each line does and **how** it works.

## How to Run Any Script

Open a terminal inside this folder (`/Users/anay/Documents/coding/Python`) and run:

```bash
python3 path/to/script.py
```

*(If `python3` is not configured in your terminal, use `/opt/homebrew/bin/python3 path/to/script.py`.)*

Tip: Read each script first, run it with a few different inputs, then try making one small change yourself!

---

## Day 1: Variables, Input, Numbers, and Printing

**Basics to know:**
- **Variables** store values so you can reuse them later (e.g., `name = "Alex"`).
- **`input()`** asks the user to type something and always returns **text** (`str`).
- **`float()`** converts text into a decimal number so Python can do math.
- **f-strings** (`f"Hello {name}"`) let you insert variable values directly inside text.

**Scripts:**
- [add_numbers.py](add_numbers.py) — *Problem:* Take two numbers from the user, add them together, and display the sum.
- [day_01_basics/temperature_converter.py](day_01_basics/temperature_converter.py) — *Problem:* Convert a temperature from Celsius to Fahrenheit using the formula `(C × 9/5) + 32`.

**Progress checklist:**
- [ ] Run `add_numbers.py` with whole numbers and decimals
- [ ] Run `temperature_converter.py` (try `0`, `100`, and `37`)

---

## Day 2: Decisions (`if`, `elif`, `else`)

**Basics to know:**
- **`if` / `elif` / `else`** let your program choose different paths based on conditions.
- **Comparison operators:** `==` (equal), `!=` (not equal), `<`, `>`, `<=`, `>=`.
- **Modulo (`%`)** gives the remainder after division (e.g., `7 % 2` is `1`).
- **Indentation** (4 spaces) tells Python which lines belong inside an `if` or `else` block.

**Scripts:**
- [day_02_decisions/even_or_odd.py](day_02_decisions/even_or_odd.py) — *Problem:* Determine whether a whole number entered by the user is even or odd.
- [day_02_decisions/grade_calculator.py](day_02_decisions/grade_calculator.py) — *Problem:* Convert a numeric score (0–100) into a letter grade (A, B, C, D, or F).

**Progress checklist:**
- [ ] Run `even_or_odd.py` with an even number, an odd number, and `0`
- [ ] Run `grade_calculator.py` with scores in different ranges

---

## Day 3: Loops (`for` and `while`)

**Basics to know:**
- A **`for` loop** repeats code a known number of times (often using `range()`).
- A **`while` loop** repeats code as long as a condition stays `True`.
- **`break`** exits a loop early when you've found what you need.
- **`import random`** loads Python's built-in module for generating random numbers.

**Scripts:**
- [day_03_loops/multiplication_table.py](day_03_loops/multiplication_table.py) — *Problem:* Print the multiplication table (1 to 10) for any number the user enters.
- [day_03_loops/number_guessing_game.py](day_03_loops/number_guessing_game.py) — *Problem:* Pick a secret random number between 1 and 20 and let the user keep guessing until they find it.

**Progress checklist:**
- [ ] Run `multiplication_table.py` and verify the output
- [ ] Play a round of `number_guessing_game.py`

---

## Day 4: Collections (`list` and `dict`)

**Basics to know:**
- A **list** (`[...]`) stores an ordered sequence of items. Use `.append()` to add an item.
- **Indexing** starts at `0` (so the first item is `items[0]`).
- A **dictionary** (`{key: value}`) maps unique keys to values, great for lookups and counting.

**Scripts:**
- [day_04_collections/todo_list.py](day_04_collections/todo_list.py) — *Problem:* Build a simple interactive to-do list where you can add tasks and view them numbered.
- [day_04_collections/word_counter.py](day_04_collections/word_counter.py) — *Problem:* Count how many times each word appears in a sentence entered by the user.

**Progress checklist:**
- [ ] Add a few tasks in `todo_list.py` and display them
- [ ] Test `word_counter.py` with a sentence that repeats some words

---

## Day 5: Functions (`def` and `return`)

**Basics to know:**
- A **function** is a reusable, named block of code created with `def`.
- **Parameters** are inputs passed into a function.
- **`return`** sends a result back to the line that called the function.
- Breaking code into functions makes programs easier to read, test, and reuse.

**Scripts:**
- [day_05_functions/simple_calculator.py](day_05_functions/simple_calculator.py) — *Problem:* Create reusable functions for add, subtract, multiply, and divide, then let the user pick an operation.

**Progress checklist:**
- [ ] Test all four operations in `simple_calculator.py`
- [ ] Try dividing by `0` to see how the function handles it safely

---

## Day 6: Error Handling and Files

**Basics to know:**
- **`try` / `except`** catches errors (like typing `"abc"` when a number is expected) so your program shows a friendly message instead of crashing.
- **`with open(filename, mode)`** opens a file and automatically closes it when done.
  - Mode `"a"` appends to the end of a file.
  - Mode `"r"` reads from a file.

**Scripts:**
- [day_06_error_handling_and_files/safe_number_adder.py](day_06_error_handling_and_files/safe_number_adder.py) — *Problem:* Upgrade Day 1's `add_numbers.py` so it keeps asking gracefully if the user types something that isn't a number.
- [day_06_error_handling_and_files/notes_saver.py](day_06_error_handling_and_files/notes_saver.py) — *Problem:* Save a short note to a text file (`notes.txt`) and read all saved notes back.

**Progress checklist:**
- [ ] Type letters into `safe_number_adder.py` and watch it recover
- [ ] Save two notes with `notes_saver.py` and read them back

---

## Day 7: Mini-Project (Putting It All Together)

**Basics to know:**
- Real programs combine everything: **variables, conditionals, loops, collections, and functions**.

**Scripts:**
- [day_07_mini_project/contact_book.py](day_07_mini_project/contact_book.py) — *Problem:* Build a menu-driven contact book where you can add contacts, look up a phone number by name, and list everyone saved.

**Progress checklist:**
- [ ] Add two contacts, search for one, and list all contacts
- [ ] Challenge: Try adding a "delete contact" option on your own!
