# Chapter 4 — Your First Python Program

## Learning objectives

By the end of this chapter, you should be able to:

- Create and save a small Python script.
- Explain what `print()` does and recognize a comment.
- Describe basic Python syntax, a statement and indentation.
- Run the script and compare its output with an expected result.
- Correct a few common mistakes in a first program.

## Prerequisites

Read Chapters 1–3. Python 3.12 should be installed, and you should know how to open a terminal or VS Code in a folder. No earlier coding experience is expected.

## 1. Your first program

In Chapter 1, you planned a task before writing code. In Chapter 2, you saw a tiny Python line. Now you will create a complete script that displays a useful message.

In your editor, create a plain-text file named `welcome.py` and enter:

```python
# Show a welcome message for the handbook.
print("Welcome to Python for AI!")
```

Save the file. The `#` begins a **comment**: a note for people reading the code. Python does not run the comment. The second line asks Python to display the text inside the parentheses.

## 2. Run the program

In the terminal, make sure you are in the folder containing `welcome.py`. Then run the command for your system:

### macOS

```bash
python3.12 welcome.py
```

### Windows PowerShell

```powershell
py -3.12 welcome.py
```

### Linux with Python 3.12 available as `python3`

```bash
python3 welcome.py
```

Expected output:

```text
Welcome to Python for AI!
```

If you run the file from VS Code, open `welcome.py` and select **Run Python File**. The output appears in VS Code's terminal panel.

## 3. Read each part of the code

1. `# Show a welcome message for the handbook.` begins with `#`, so Python treats the rest of that line as a comment. It explains the purpose to a human reader.
2. `print` is the name of a built-in Python function that displays information.
3. The parentheses after `print` contain the value to display.
4. The double quotation marks surround a text value. They tell Python where the text begins and ends; they are not shown in the output.
5. The exclamation mark is inside the quotation marks, so it is part of the displayed text.

The second line is a **statement**, an instruction Python can carry out. The text in quotation marks is a **string** value. The call to `print(...)` displays it. You do not need to know how functions are built to use this built-in function; functions are taught more fully later.

## 4. Walk through execution

When you run `welcome.py`, the interpreter starts at the first line and reads the file in order:

1. It sees the comment and uses it as a note; there is no output for that line.
2. It reaches the `print(...)` statement.
3. It displays the string between the quotation marks.
4. The script reaches its end, so it stops.

The command you typed starts Python and names the file. The message printed by the program is its **output**. The command itself is not part of the Python script.

## 5. Syntax and indentation

**Syntax** means the writing rules of a programming language. Python expects matching quotation marks and parentheses in this example. A small change such as removing a closing parenthesis makes the instruction incomplete.

Python uses **indentation**, spaces at the start of a line, to show which lines belong inside some structures. This first program does not need an indented line, so both lines start at the left edge. Chapter 10 will use indentation with conditions; for now, do not add spaces before `print`.

## Common mistakes and corrections

- **Missing a quote:** `print("Welcome!)` has no closing quote. Add the matching quotation mark: `print("Welcome!")`.
- **Missing a parenthesis:** `print("Welcome!"` is incomplete. Add the final `)`.
- **Using curly quotation marks:** word processors may change `"` into `“` and `”`. Replace them with straight quotation marks typed in the editor.
- **Forgetting to save:** save `welcome.py` before running it. VS Code may save automatically when using its run button, but save explicitly while learning.
- **Running the command in the wrong folder:** change the terminal to the folder containing `welcome.py`, or provide the file's path.
- **Adding spaces before the first statement:** remove the extra spaces. This simple program has no block that requires indentation.

## Guided exercise

Change the message to `I can run my first Python script.` Save the file and run it again. Predict the output before you run it.

**Hint:** Python prints the text inside the quotation marks, including punctuation.

## Independent exercise

Create a file named `learning_note.py`. Add a comment that describes the program, then add one `print()` statement that displays a short learning goal of your own. Run the file.

**Hint:** Put the comment on a line beginning with `#`. Put the message between straight quotation marks inside `print(...)`.

## Knowledge check

1. What does `#` mark in this program?
2. Which words will appear in the output: the text inside the quotation marks, the quotation marks, or both?
3. Is the command `python3.12 welcome.py` part of the Python source code?
4. Name two syntax details that must be correct in the `print()` line.

## Worked answers

### Guided exercise answer

The output is:

```text
I can run my first Python script.
```

### Independent exercise example

```python
# Keep a reminder of today's goal.
print("I will practice one small step.")
```

Expected output:

```text
I will practice one small step.
```

### Knowledge check answers

1. `#` marks a comment, which Python ignores while running the script.
2. The text appears, but the quotation marks do not.
3. No. It is a terminal command that asks the interpreter to run the source file.
4. Keep the opening and closing parentheses and the matching straight quotation marks.

## Summary

A Python script is a saved file of instructions. A comment explains the code to people, and `print()` displays a value as output. Python follows its syntax rules, so save the file and check punctuation carefully before running it.

## Official references

- [Python 3.12 tutorial: using the interpreter](https://docs.python.org/3.12/tutorial/interpreter.html)
- [Python 3.12 built-in function `print`](https://docs.python.org/3.12/library/functions.html#print)
- [Python lexical analysis: comments](https://docs.python.org/3.12/reference/lexical_analysis.html#comments)
- [Getting started with Python in VS Code](https://code.visualstudio.com/docs/python/python-tutorial)

---

[← Chapter 3 — Installing and Setting Up Python](03-installing-and-setting-up-python.md) · [Next: Chapter 5 — Understanding How Python Works →](05-understanding-how-python-works.md)
