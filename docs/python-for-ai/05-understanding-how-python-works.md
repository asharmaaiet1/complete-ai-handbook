# Chapter 5 — Understanding How Python Works

## Learning objectives

By the end of this chapter, you should be able to:

- Explain the roles of Python source code, an interpreter and a script.
- Describe what happens when a script is run, in simple steps.
- Tell the difference between running a saved script and using Python interactively.
- Trace a short script from its first instruction to its output.
- Recognize beginner syntax and runtime errors.

## Prerequisites

Read Chapters 1–4 and try running `welcome.py` from Chapter 4. You should know that a script is a saved file and that `print()` displays output. No advanced knowledge is needed.

## 1. The interpreter runs Python instructions

The **Python interpreter** is software that runs Python programs. A `.py` file contains **source code**: the readable instructions a person wrote in Python. When you run a script, the interpreter checks and processes those instructions and carries them out. You see any output the program asks to display.

For a beginner, picture the process this way:

1. You write and save source code in a `.py` script.
2. You start the interpreter and give it the script's name.
3. The interpreter checks the code's structure and carries out its instructions in order.
4. The program may display output, create a result, or finish without displaying anything.

This is a useful model, not a description of every internal implementation detail. CPython, the most commonly used Python implementation, performs internal translation steps before executing instructions. You do not need to understand those internal steps to write your first programs.

## 2. Trace a script

Save these three lines in a file named `steps.py`:

```python
print("Open the notebook.")
print("Write one idea.")
print("Close the notebook.")
```

Run the file from its folder:

```text
python steps.py
```

Use `python3.12 steps.py` on macOS, `py -3.12 steps.py` in Windows PowerShell, or `python3 steps.py` on Linux when that command reports Python 3.12.

Expected output:

```text
Open the notebook.
Write one idea.
Close the notebook.
```

### Execution walkthrough

The interpreter processes the file from top to bottom:

1. The first `print()` displays `Open the notebook.`
2. The second `print()` displays `Write one idea.` on the next line.
3. The third `print()` displays `Close the notebook.` on the next line.
4. There are no more instructions, so the script finishes.

Each `print()` creates one line of visible output. The order in the output matches the order of the statements in the file. This is how you can trace a program even before learning variables or loops.

### Statements and expressions

A **statement** is a complete instruction in a program. An **expression** is a piece of code that Python evaluates to a value. The text value in quotation marks in `print("One idea")` is an expression; the complete line is an instruction that displays it. You have already seen statements in Chapter 4. The difference matters because a value does not always appear on screen by itself.

For example, this is valid in a script:

```python
"One idea"
```

The script evaluates the text expression, but has no instruction to display it, so it produces no visible output. At the interactive `>>>` prompt, Python displays the result of an expression so you can inspect it. `print(...)` explicitly displays a value in either place.

## 3. A script and the interactive prompt

A **script** is saved in a file, so its instructions remain available after you close the editor. You run the file by giving its name to Python.

Python can also run interactively: it shows a prompt where you enter one instruction at a time and see the result immediately. This prompt is often called the **Python shell** or **REPL**. REPL means “read, evaluate, print, loop”: Python reads what you type, evaluates it, displays a result, and waits for another instruction. In a terminal, the prompt may look like `>>>`.

For example, at the interactive prompt, type the following after `>>>`:

```pycon
>>> print("One line at a time")
One line at a time
```

The `>>>` characters are the prompt, not part of the Python instruction. In VS Code, the Python extension can open an interactive terminal, or you can start Python from a terminal by running the version command without a file name. To leave the basic prompt, type `exit()` and press Enter. For now, use saved scripts for exercises so you can see and reuse the whole program.

## 4. What a command does

The command has two parts: the name of the interpreter and the path or name of the script. For example:

```bash
python3.12 steps.py
```

Here, `python3.12` starts that Python version and `steps.py` tells it which file to run. If the terminal is not in the folder containing `steps.py`, Python cannot find the file unless you give a path to it. The command is typed into the terminal; it is not copied into the `.py` file.

## 5. Errors during execution

When Python reads a script, it checks whether its syntax is valid. A **syntax error** means the code does not follow Python's writing rules, such as a missing quote or parenthesis. Python shows an error message and a location to help you find the problem. It does not continue normally with a malformed script.

Some errors happen only when an instruction runs. These are **runtime errors**. For example, asking Python to open a file that is not present can fail while the program is running. The interpreter reports the problem instead of silently producing a made-up answer. Later chapters will teach error handling; for now, read the last line of the message and check the file and line it names.

## Common mistakes and corrections

- **Typing `>>>` into a script:** that is the interactive prompt marker. Put only `print("...")` in the `.py` file.
- **Typing a terminal command inside Python code:** `python steps.py` belongs in the terminal. The script should contain Python instructions only.
- **Running the wrong file:** check the command's filename and the folder shown in the terminal.
- **Expecting output from every script:** a program only displays something when it includes an instruction that does so. A script can run successfully and show nothing.
- **Reading only the first line of an error:** read the final error line and the nearby line number, then compare it with the source code.
- **Assuming the interpreter understands your intention:** correct the source code when it reports invalid syntax; Python follows written instructions, not guessed intent.

## Guided exercise

In `steps.py`, switch the second and third `print()` statements. Before running it, write down the output you expect. Run the script and compare the order with your prediction.

**Hint:** The interpreter follows the order of statements in the file.

## Independent exercise

Create `three_things.py` with three `print()` statements that list three steps for a task you know. Run it and explain how each source line corresponds to one output line.

**Hint:** Use one complete `print("text")` statement per step and save the file before running it.

## Knowledge check

1. What does the Python interpreter do?
2. What is the difference between a script and an interactive prompt?
3. Are the characters `>>>` part of the code you type at the prompt?
4. If the script contains three `print()` statements in order, what controls the order of the output lines?
5. What is one useful thing to check when Python reports an error?

## Worked answers

### Guided exercise answer

After swapping the second and third statements, the output is:

```text
Open the notebook.
Close the notebook.
Write one idea.
```

The output order changes because the second and third instructions changed places in the file.

### Independent exercise example

```python
print("Choose a book.")
print("Read a page.")
print("Write down one new idea.")
```

Expected output:

```text
Choose a book.
Read a page.
Write down one new idea.
```

Each statement produces one output line in the same order as the file.

### Knowledge check answers

1. It checks and runs Python instructions.
2. A script is saved in a file and can be run again. An interactive prompt accepts one instruction at a time and responds immediately.
3. No. `>>>` is a visual prompt showing where input goes.
4. The order of the statements in the script controls the output order.
5. Check the error message's final line, the line number it names, the syntax on that line, and whether the command points to the intended file.

## Summary

The interpreter runs a script's source code. A script stores instructions in a file; the interactive prompt lets you try instructions one at a time. The interpreter processes instructions in order and displays output when the program asks it to. Error messages help locate code that Python cannot run.

## Official references

- [Python 3.12 tutorial: using the interpreter](https://docs.python.org/3.12/tutorial/interpreter.html)
- [Python glossary](https://docs.python.org/3/glossary.html)

---

[← Chapter 4 — Your First Python Program](04-your-first-python-program.md) · **Next: Chapter 6 — Variables and Data Types — Coming soon**
