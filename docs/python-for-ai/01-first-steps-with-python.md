# Set Up Python and Learn Your First Concepts

This is a setup and orientation lesson before Chapter 1. It introduces just enough programming and Python to help you get ready for the numbered lessons. It does not replace Chapters 1–12; each chapter will teach its subject carefully and separately.

## Learning objectives

By the end of this lesson, you should be able to:

- Explain what a program is and name the tools used to run one.
- Install or check Python 3.12 and run a small Python file on macOS, Windows or Linux.
- Create a project-specific environment without installing AI packages.
- Read a few Python values, calculations and a simple condition.
- Predict and explain the output of a short example.

## What is programming?

Programming means writing clear instructions that a computer can follow. A **program** is a set of those instructions. A **problem-solving plan**, sometimes called an algorithm, is the ordered set of steps we want the program to follow. For example: read a measurement, compare it with a chosen limit, then show a message.

Python is one language for writing such instructions. In this handbook, Python is a tool for working with data and AI. Learning Python begins with ordinary programs; installing Python does not make a program intelligent.

## Tools you will use

- A **terminal** is a text window where you type commands to your computer. macOS calls its app Terminal; on Windows, this lesson uses PowerShell; Linux distributions provide a terminal app.
- A **text editor** is an app for writing and saving text files. Visual Studio Code (VS Code) is one option. A plain text editor also works for the first examples. Do not use a word processor that adds formatting.
- A **Python interpreter** is the program that reads Python instructions and carries them out.
- A **script** is a saved text file of Python instructions. Python scripts usually end in `.py`.
- A **project environment** is a folder that keeps a project's optional Python packages separate from other projects. We will use the name `.venv`.

You do not need prior programming knowledge. The commands below assume you have opened a terminal in the handbook's main folder—the folder containing `mkdocs.yml` and `requirements-dev.txt`.

If you use VS Code, choose **File → Open Folder** and select the handbook folder, then choose **Terminal → New Terminal**. The new terminal opens at that folder. In another editor, open a terminal and move to the handbook folder using `cd` followed by that folder's location. The commands below expect you to be in the folder where the named file is saved.

## Install or check Python

This handbook currently uses Python 3.12. Get the official installer or operating-system package from [Python downloads](https://www.python.org/downloads/). On Linux, Python is usually installed through the distribution's package manager; package names vary by distribution.

### macOS

1. Download and run the Python 3.12 macOS installer from the official Python downloads page.
2. Open the Terminal app. Run:

   ```bash
   python3.12 --version
   ```

3. You should see output beginning with `Python 3.12`. The final numbers can differ, for example `Python 3.12.8`.

### Windows

1. Download and run the Python 3.12 Windows installer from the official Python downloads page. Keep the Python launcher option enabled if the installer offers it.
2. Open PowerShell. Run:

   ```powershell
   py -3.12 --version
   ```

3. You should see output beginning with `Python 3.12`.

### Linux

Use your distribution's package manager to install Python 3.12 and its `venv` support. For Ubuntu releases that provide these package names, run:

```bash
sudo apt update
sudo apt install python3.12 python3.12-venv
```

`sudo` asks the operating system to run the package-management command with administrator permission. Read the prompt before entering your computer password. On another Linux distribution, follow that distribution's official Python installation instructions; package names and available versions differ.

Check the installation:

```bash
python3.12 --version
```

The result should begin with `Python 3.12`. If a command is not found, Python may not be installed or your terminal may need to be reopened after installation. If your distribution does not offer Python 3.12, use its official instructions for installing that version rather than substituting a different version without checking compatibility.

## Create a project environment

The standard library is the set of modules included with Python. The examples in this lesson use only the standard library, so no third-party packages or AI libraries are needed.

Create `.venv` from the handbook's main folder:

### macOS and Linux

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

### Windows PowerShell

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
```

The first command asks Python to run its built-in `venv` tool and create a folder named `.venv`. The second command activates that environment in the current terminal. The prompt often begins with `(.venv)` when activation worked. If PowerShell prevents activation, you can still run Python by using `.venv\Scripts\python.exe` in place of `python` below.

The handbook's `requirements-dev.txt` contains tools for building and checking the handbook. You do not need to install it to run these lessons. Later, when you want to work on the handbook itself, install those tools from its main folder with:

```text
python -m pip install -r requirements-dev.txt
```

`pip` is Python's package installer. The `-r` option tells it to read the requested package versions from the named file. Keep this maintainer setup separate from the beginner examples; do not install AI libraries for this lesson.

## Write and run your first program

In your text editor, create a file named `hello.py` in the handbook's main folder. Type this line and save the file:

```python
print("Hello, Python!")
```

From the same folder, run it:

### macOS and Linux

```bash
python3.12 hello.py
```

### Windows PowerShell

```powershell
py -3.12 hello.py
```

Expected output:

```text
Hello, Python!
```

The command starts the Python interpreter and gives it the script file to read. `print(...)` tells Python to display the text inside the parentheses. The text in quotation marks is a **string**, which is Python's name for text. The whole line is a **statement**: an instruction for Python to carry out. The value inside `print(...)` is an **expression**: a piece of code that produces a value.

Python normally runs a script from its first line to its last line. A blank line can make related steps easier to see; it does not change this program's result. Chapter 4 will build on this first program, and Chapter 5 will explain the interpreter and execution flow in more detail.

## See values, a calculation and a condition

The maintained example uses made-up equipment data. It applies a plain rule to one reading; the rule is not a trained AI model and the example limit is not safety advice. The dataset is synthetic and describes no real equipment.

Open `code-examples/python/01_first_steps.py`. Its contents are:

```python
equipment_id = "unit-7"
temperature_c = 60 + 8.5
review_limit_c = 70.0
has_reading = True

is_above_review_limit = temperature_c >= review_limit_c

if not has_reading:
    result = "send for review because the reading is missing"
elif is_above_review_limit:
    result = "send for review because the reading reached the example limit"
else:
    result = "keep the reading for later analysis"

print(f"{equipment_id}: {result}.")
```

Run it from the handbook's main folder:

```text
python code-examples/python/01_first_steps.py
```

On macOS or Linux, if `python` is not the Python 3.12 interpreter, use `python3.12` instead. In PowerShell, use `py -3.12` before the script path, or use `.venv\Scripts\python.exe` if you skipped activation.

Expected output:

```text
unit-7: keep the reading for later analysis.
```

Trace the main values before reading the explanation:

After these lines run, the values are:

- `equipment_id` is the string `"unit-7"`.
- `temperature_c` is the float `68.5`.
- `review_limit_c` is the float `70.0`.
- `has_reading` is the Boolean `True`.
- `is_above_review_limit` is the Boolean `False`.

Read the program step by step:

1. `equipment_id = "unit-7"` gives the text value on the right the name on the left. A **variable** is a name that lets a program refer to a value. Here, `=` assigns a value to a name; it does not ask a question.
2. `temperature_c = 60 + 8.5` adds two numbers. The expression `60 + 8.5` produces `68.5`, which is then assigned to `temperature_c`.
3. `review_limit_c = 70.0` assigns another decimal number. The number is a made-up comparison limit for this example.
4. `has_reading = True` assigns a Boolean value. A Boolean can be `True` or `False`.
5. The blank line separates the example's data from its decision. Python ignores this blank line.
6. `temperature_c >= review_limit_c` compares `68.5` with `70.0`. The operator `>=` means “greater than or equal to.” Since `68.5` is less than `70.0`, the expression produces `False`. That Boolean is assigned to `is_above_review_limit`.
7. `if not has_reading:` checks whether `has_reading` is false. `not` reverses a Boolean, so `not True` is `False`. The colon ends the condition line.
8. The four spaces before the next line are **indentation**. They show that the assignment belongs to the `if` condition. Since the condition is false, this line is skipped.
9. `elif` means “else if.” Python checks this condition only if the `if` condition was false. Here `is_above_review_limit` is also false, so its indented line is skipped.
10. `else` handles the remaining case. Its indented assignment runs and stores the message that the reading can be kept for later analysis.
11. `print(...)` displays the final message. The `f` marks a formatted string; Python replaces `{equipment_id}` and `{result}` with their current values.

Python gives values different **types**, which tell it what kind of value it is handling. The example has strings (`str`) for text, a float (`float`) for a decimal number, and a Boolean (`bool`) for a true/false value. A whole number such as `60` is an integer (`int`). The `+` operator performs addition on the two number values here. Chapter 6 teaches variables and types; Chapter 7 teaches operators and expressions; Chapter 10 teaches conditions in depth.

### A small preview of type conversion

Text that looks like a number is still text until the program converts it. This example uses `float(...)` to convert text into a decimal number:

```python
reading_text = "68.5"
reading_number = float(reading_text)
print(reading_number + 1.5)
```

Expected output:

```text
70.0
```

Before conversion, `reading_text` is a string. `float(reading_text)` produces the number `68.5`; adding `1.5` then produces `70.0`. If the text were `"warm"`, Python could not convert it to a number and would show a `ValueError`. Chapter 9 will explain conversion and reading keyboard input with `input()` step by step. For now, remember that `input()` gives a program text, even when a person types digits.

## Guided exercise

In `01_first_steps.py`, change `temperature_c = 60 + 8.5` to `temperature_c = 72.0`. Before running the script, predict which condition will be true. Run it and compare your prediction with this expected output:

```text
unit-7: send for review because the reading reached the example limit.
```

Then restore `temperature_c = 60 + 8.5` so the example has its original output again.

## Independent exercise

Copy the example into a new file named `my_first_check.py`. Change the equipment name to `unit-12` and set `temperature_c` to `70.0`. Run the new file.

**Hint:** `>=` includes values that are equal. Trace the comparison before deciding which message is selected.

**Worked answer:** `70.0 >= 70.0` produces `True`, so the second condition is selected. The output is:

```text
unit-12: send for review because the reading reached the example limit.
```

## Common errors and how to fix them

- **“command not found” or “Python was not found”:** Python may not be installed, or the terminal may not see it yet. Recheck the version command for your operating system and reopen the terminal after installation.
- **“can't open file” or “No such file”:** the terminal is probably in a different folder. Move to the handbook's main folder, where `mkdocs.yml` is located, and run the command again.
- **`SyntaxError`:** Python could not understand the line. Check spelling, quotes, parentheses and the colon at the end of `if`, `elif` or `else` lines.
- **`IndentationError`:** a line inside a condition is not indented consistently. Use four spaces for the lines that belong to each condition.
- **Confusing `=` with `==`:** `temperature_c = 70.0` assigns a value; `temperature_c == 70.0` compares two values and produces `True` or `False`.
- **`ValueError` from `float(...)`:** the text is not written as a number that Python can convert. Use numeric text such as `"68.5"` for this example.

## What comes next

This orientation page previews a few ideas so the first numbered chapter feels less unfamiliar. It is not intended to teach twelve chapters at once. Chapter 1 begins with programming and algorithms; later chapters introduce Python, setup, scripts, values, operators, input, conditions, loops and problem-solving in their approved order. Ordinary `if` conditions are rules written by a programmer. A trained AI model is learned from data and is a different topic.

## References

- [Python downloads](https://www.python.org/downloads/)
- [Python 3.12 tutorial: an informal introduction](https://docs.python.org/3.12/tutorial/introduction.html)
- [Python 3.12 tutorial: `if` statements](https://docs.python.org/3.12/tutorial/controlflow.html#tut-if)
- [Python 3.12 `venv` documentation](https://docs.python.org/3.12/library/venv.html)

---

[← Module overview: Python for AI](index.md) · [Next: Chapter 1 — Introduction to Programming →](01-introduction-to-programming.md)
